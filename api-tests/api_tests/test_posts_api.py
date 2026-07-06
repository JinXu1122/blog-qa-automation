# Posts API Tests
import pytest

@pytest.mark.posts
@pytest.mark.api
class TestPostsAPI:
    """Test cases for Posts API endpoints"""

    def test_get_posts_returns_empty_array(self, api_client):
        """GET /api/posts returns empty array initially"""
        response = api_client.get('/api/posts')
        assert response.status_code == 200
        assert response.json() == []

    def test_post_creates_new_post(self, api_client):
        """POST /api/posts creates a new post"""
        response = api_client.post('/api/posts', json={
            "title": "Test Post",
            "summary": "Test Summary",
            "content": "Test Content",
            "categoryId": None
        })
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Post"
        assert data["summary"] == "Test Summary"
        assert data["content"] == "Test Content"
        assert data["categoryId"] is None
        assert data["viewCount"] == 0
        assert "id" in data

    def test_post_with_category(self, api_client):
        """POST /api/posts creates post with category"""
        response = api_client.post('/api/posts', json={
            "title": "Tech Post",
            "summary": "Summary",
            "content": "Content",
            "categoryId": 1
        })
        assert response.status_code == 201
        assert response.json()["categoryId"] == 1

    def test_post_missing_required_fields(self, api_client):
        """POST /api/posts returns 400 for missing fields"""
        response = api_client.post('/api/posts', json={
            "title": "Missing Data"
        })
        assert response.status_code == 400

    def test_get_posts_returns_all_posts(self, api_client):
        """GET /api/posts returns all created posts"""
        # Create 3 posts
        for i in range(3):
            api_client.post('/api/posts', json={
                "title": f"Post {i+1}",
                "summary": f"S{i+1}",
                "content": f"C{i+1}",
                "categoryId": None
            })

        response = api_client.get('/api/posts')
        assert response.status_code == 200
        assert len(response.json()) == 3

    def test_get_posts_with_search(self, api_client):
        """GET /api/posts with search query"""
        api_client.post('/api/posts', json={
            "title": "JavaScript Guide",
            "summary": "JS",
            "content": "Content",
            "categoryId": None
        })
        api_client.post('/api/posts', json={
            "title": "Python Tutorial",
            "summary": "Py",
            "content": "Content",
            "categoryId": None
        })

        response = api_client.get('/api/posts?q=JavaScript')
        assert response.status_code == 200
        posts = response.json()
        assert len(posts) == 1
        assert posts[0]["title"] == "JavaScript Guide"

    def test_get_posts_with_category_filter(self, api_client):
        """GET /api/posts with category filter"""
        api_client.post('/api/posts', json={
            "title": "Tech Post",
            "summary": "Tech",
            "content": "Content",
            "categoryId": 1
        })
        api_client.post('/api/posts', json={
            "title": "Life Post",
            "summary": "Life",
            "content": "Content",
            "categoryId": 2
        })

        response = api_client.get('/api/posts?category=tech')
        assert response.status_code == 200
        posts = response.json()
        assert len(posts) == 1
        assert posts[0]["title"] == "Tech Post"
        assert posts[0]["categoryId"] == 1

    def test_get_posts_category_filter_life(self, api_client):
        """GET /api/posts with Life category filter"""
        api_client.post('/api/posts', json={
            "title": "Life Post",
            "summary": "Life",
            "content": "Content",
            "categoryId": 2
        })

        response = api_client.get('/api/posts?category=life')
        assert response.status_code == 200
        posts = response.json()
        assert len(posts) == 1
        assert posts[0]["title"] == "Life Post"
        assert posts[0]["categoryId"] == 2

    def test_get_posts_category_filter_thoughts(self, api_client):
        """GET /api/posts with Thoughts category filter"""
        api_client.post('/api/posts', json={
            "title": "Thoughts Post",
            "summary": "Thoughts",
            "content": "Content",
            "categoryId": 3
        })

        response = api_client.get('/api/posts?category=thoughts')
        assert response.status_code == 200
        posts = response.json()
        assert len(posts) == 1
        assert posts[0]["title"] == "Thoughts Post"
        assert posts[0]["categoryId"] == 3

    def test_get_post_by_id(self, api_client, sample_post):
        """GET /api/posts/:id returns specific post"""
        post_id = sample_post["id"]
        response = api_client.get(f'/api/posts/{post_id}')
        assert response.status_code == 200
        assert response.json()["title"] == "Sample Post"

    def test_get_nonexistent_post(self, api_client):
        """GET /api/posts/:id returns 404 for non-existent post"""
        response = api_client.get('/api/posts/99999')
        assert response.status_code == 404

    def test_delete_post(self, api_client, sample_post):
        """DELETE /api/posts/:id removes post"""
        post_id = sample_post["id"]
        response = api_client.delete(f'/api/posts/{post_id}')
        assert response.status_code == 200

        # Verify deleted
        get_response = api_client.get(f'/api/posts/{post_id}')
        assert get_response.status_code == 404

    def test_posts_ordered_by_created_at_desc(self, api_client):
        """Posts are ordered by created_at descending (newest first)"""
        import time

        # Create first post and capture ID
        response1 = api_client.post('/api/posts', json={
            "title": "First Post",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })
        first_id = response1.json()["id"]

        time.sleep(0.1)  # Ensure different timestamps

        # Create second post and capture ID
        response2 = api_client.post('/api/posts', json={
            "title": "Second Post",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })
        second_id = response2.json()["id"]

        # Get all posts
        response = api_client.get('/api/posts')
        posts = response.json()

        # Find our posts in the list
        first_post = next((p for p in posts if p["id"] == first_id), None)
        second_post = next((p for p in posts if p["id"] == second_id), None)

        assert first_post is not None
        assert second_post is not None

        # Newer post (Second) should be first
        assert posts[0]["id"] == second_id
        assert posts[0]["title"] == "Second Post"
        # Older post (First) should be second
        assert posts[1]["id"] == first_id
        assert posts[1]["title"] == "First Post"

    def test_view_count_increments_on_get(self, api_client, sample_post):
        """View count increments when viewing a post via GET /api/posts/:id"""
        post_id = sample_post["id"]

        # Get initial view count
        response = api_client.get(f'/api/posts/{post_id}')
        assert response.status_code == 200
        initial_count = response.json()["viewCount"]

        # View again - count should increment by 1
        response = api_client.get(f'/api/posts/{post_id}')
        assert response.status_code == 200
        new_count = response.json()["viewCount"]
        assert new_count == initial_count + 1

    def test_view_count_increments_on_each_view(self, api_client):
        """View count increments with each GET request"""
        # Create a post
        create_response = api_client.post('/api/posts', json={
            "title": "View Count Test",
            "summary": "Test",
            "content": "Content",
            "categoryId": None
        })
        post_id = create_response.json()["id"]

        # Get initial count
        response1 = api_client.get(f'/api/posts/{post_id}')
        count1 = response1.json()["viewCount"]

        # View again
        response2 = api_client.get(f'/api/posts/{post_id}')
        count2 = response2.json()["viewCount"]

        # View third time
        response3 = api_client.get(f'/api/posts/{post_id}')
        count3 = response3.json()["viewCount"]

        # Each view should increment
        assert count2 > count1
        assert count3 > count2

    def test_get_posts_includes_category_id(self, api_client):
        """GET /api/posts includes categoryId for posts with categories"""
        api_client.post('/api/posts', json={
            "title": "Tech Category Post",
            "summary": "Tech",
            "content": "Content",
            "categoryId": 1
        })

        response = api_client.get('/api/posts')
        assert response.status_code == 200
        posts = response.json()
        # Should include categoryId
        tech_post = next((p for p in posts if p["title"] == "Tech Category Post"), None)
        assert tech_post is not None
        assert tech_post["categoryId"] == 1

    def test_get_post_by_id_includes_category_object(self, api_client):
        """GET /api/posts/:id includes full category object"""
        api_client.post('/api/posts', json={
            "title": "Life Category Post",
            "summary": "Life",
            "content": "Content",
            "categoryId": 2
        })

        # Get the post ID
        list_response = api_client.get('/api/posts')
        posts = list_response.json()
        post_id = posts[0]["id"]

        # Get by ID should include category object
        response = api_client.get(f'/api/posts/{post_id}')
        assert response.status_code == 200
        post = response.json()
        assert post["category"] is not None
        assert post["category"]["name"] == "Life"
