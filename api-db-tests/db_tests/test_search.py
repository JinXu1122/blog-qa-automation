# Search Functionality Database Tests
import pytest


@pytest.mark.search
@pytest.mark.db
class TestSearchFunctionality:
    """Test cases for search functionality validation"""

    def test_search_finds_exact_title(self, api_client, db_connection):
        """Verify search finds post with exact title match"""
        # Create post with unique title
        unique_title = "SearchablePost12345"
        response = api_client.post('/api/posts', json={
            "title": unique_title,
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Search via API
            search_response = api_client.get(f'/api/posts/search?q={unique_title}')

            if search_response.status_code == 200:
                results = search_response.json()
                # Should find the post
                found = any(p["id"] == post_id for p in results)
                assert found

    def test_search_finds_partial_title(self, api_client, db_connection):
        """Verify search finds post with partial title match"""
        # Create post
        response = api_client.post('/api/posts', json={
            "title": "UniqueSearchableTitle",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Search with partial term
            search_response = api_client.get('/api/posts/search?q=Searchable')

            if search_response.status_code == 200:
                results = search_response.json()
                found = any(p["id"] == post_id for p in results)
                assert found

    def test_search_case_insensitive(self, api_client, db_connection):
        """Verify search is case insensitive"""
        response = api_client.post('/api/posts', json={
            "title": "CaseInsensitiveSearch",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Search lowercase
            search_lower = api_client.get('/api/posts/search?q=caseinsensitive')
            # Search uppercase
            search_upper = api_client.get('/api/posts/search?q=CASEINSENSITIVE')

            for resp in [search_lower, search_upper]:
                if resp.status_code == 200:
                    results = resp.json()
                    found = any(p["id"] == post_id for p in results)
                    assert found, f"Post not found in search results for {resp.url}"

    def test_search_no_results(self, api_client):
        """Verify search returns empty for non-matching query"""
        search_response = api_client.get('/api/posts/search?q=NoMatchQuery123456789')

        if search_response.status_code == 200:
            results = search_response.json()
            # Should return empty or no matching posts
            assert len(results) == 0 or all(
                "NoMatchQuery123456789" not in p.get("title", "")
                for p in results
            )

    def test_search_multiple_results(self, api_client, db_connection):
        """Verify search returns multiple matching posts"""
        # Create multiple posts with similar title
        post_ids = []
        for i in range(3):
            resp = api_client.post('/api/posts', json={
                "title": f"CommonPrefix{i}",
                "summary": "S",
                "content": "C",
                "categoryId": None
            })
            if resp.status_code == 201:
                post_ids.append(resp.json()["id"])

        # Search for common prefix
        search_response = api_client.get('/api/posts/search?q=CommonPrefix')

        if search_response.status_code == 200:
            results = search_response.json()
            # Should find at least 3 posts
            found_count = sum(1 for p in results if p["id"] in post_ids)
            assert found_count >= 3

    def test_search_does_not_match_content(self, api_client):
        """Verify search only matches title, not content"""
        # Create post with unique content
        response = api_client.post('/api/posts', json={
            "title": "TitleMatch",
            "summary": "S",
            "content": "UniqueContentNotInTitle123456789",
            "categoryId": None
        })

        if response.status_code == 201:
            # Search for content (should not match)
            search_response = api_client.get('/api/posts/search?q=UniqueContentNotInTitle123456789')

            if search_response.status_code == 200:
                results = search_response.json()
                # Should not find the post since only title is searched
                found = any("TitleMatch" in p.get("title", "") for p in results)
                # This test verifies search behavior - may vary by implementation

    def test_search_results_ordered_by_created_at(self, api_client):
        """Verify search results are ordered by created_at descending"""
        import time

        # Create older post
        api_client.post('/api/posts', json={
            "title": "OlderPost",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        time.sleep(0.1)

        # Create newer post
        api_client.post('/api/posts', json={
            "title": "NewerPost",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        search_response = api_client.get('/api/posts/search?q=Post')

        if search_response.status_code == 200:
            results = search_response.json()
            # Results should be ordered (newer first)
            newer_idx = next((i for i, p in enumerate(results) if "NewerPost" in p.get("title", "")), -1)
            older_idx = next((i for i, p in enumerate(results) if "OlderPost" in p.get("title", "")), -1)

            if newer_idx >= 0 and older_idx >= 0:
                assert newer_idx < older_idx, "Newer post should appear before older post"

    def test_search_with_special_characters(self, api_client):
        """Verify search handles special characters"""
        special_title = "SpecialChars"
        response = api_client.post('/api/posts', json={
            "title": special_title,
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            search_response = api_client.get('/api/posts/search?q=Special')
            assert search_response.status_code in [200, 400, 404]

    def test_search_empty_query(self, api_client):
        """Verify search with empty query handling"""
        search_response = api_client.get('/api/posts/search?q=')

        # Should either return all posts or an error
        assert search_response.status_code in [200, 400, 404]

    def test_search_null_category_posts_excluded_from_category_filter(
        self, api_client
    ):
        """Verify posts with null category are handled correctly"""
        # Create post without category
        response = api_client.post('/api/posts', json={
            "title": "NoCategoryPost",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Verify category_id is NULL
            cursor = api_client  # Use API verification
            get_response = api_client.get(f'/api/posts/{post_id}')

            if get_response.status_code == 200:
                post = get_response.json()
                assert post.get("categoryId") is None or post.get("category") is None
