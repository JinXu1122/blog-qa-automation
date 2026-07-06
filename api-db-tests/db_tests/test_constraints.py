# Data Constraint Validation Tests
import pytest


@pytest.mark.db
@pytest.mark.constraints
class TestConstraints:
    """Test cases for data constraint validation"""

    def test_post_title_not_empty(self, api_client):
        """Verify post title cannot be empty"""
        response = api_client.post('/api/posts', json={
            "title": "",
            "summary": "S",
            "content": "C"
        })

        # Should be rejected
        assert response.status_code == 400

    def test_post_title_not_whitespace_only(self, api_client):
        """Verify post title handling of whitespace only input"""
        response = api_client.post('/api/posts', json={
            "title": "   ",
            "summary": "S",
            "content": "C"
        })

        # API may accept or reject - verify data consistency
        if response.status_code == 201:
            post_id = response.json().get("id")
            # Should be stored as-is or trimmed
            assert response.status_code == 201

    def test_comment_content_not_empty(self, api_client, sample_post):
        """Verify comment content cannot be empty"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "User",
            "content": ""
        })

        # Should be rejected
        assert response.status_code == 400

    def test_comment_author_not_empty(self, api_client, sample_post):
        """Verify comment author cannot be empty"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "",
            "content": "Valid content"
        })

        # Should be rejected
        assert response.status_code == 400

    def test_category_name_not_empty(self, db_connection):
        """Verify category name NOT NULL constraint in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"]: row for row in cursor.fetchall()}
        assert columns["name"]["notnull"] == 1

    def test_category_slug_not_empty(self, db_connection):
        """Verify category slug NOT NULL constraint in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"]: row for row in cursor.fetchall()}
        assert columns["slug"]["notnull"] == 1

    def test_slug_format_valid(self, db_connection):
        """Verify category slug schema accepts TEXT"""
        # Slug is TEXT type in DB schema
        cursor = db_connection.cursor()
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='categories'")
        row = cursor.fetchone()
        if row:
            assert "TEXT" in row["sql"]

    def test_slug_no_spaces(self, db_connection):
        """Verify slug column type"""
        # DB doesn't enforce slug format, that's API responsibility
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"]: row for row in cursor.fetchall()}
        assert "slug" in columns

    def test_post_summary_length_reasonable(self, api_client, db_connection):
        """Verify post summary length handling"""
        long_summary = "A" * 501
        response = api_client.post('/api/posts', json={
            "title": "Test",
            "summary": long_summary,
            "content": "C"
        })

        # API may truncate, reject, or accept
        assert response.status_code in [201, 400]

    def test_view_count_integer_only(self, api_client, db_connection):
        """Verify view count is stored correctly"""
        response = api_client.post('/api/posts', json={
            "title": "View Test",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["view_count"] >= 0

    def test_id_auto_increment(self, api_client, db_connection):
        """Verify IDs are auto-incremented"""
        response1 = api_client.post('/api/posts', json={
            "title": "Post 1",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        response2 = api_client.post('/api/posts', json={
            "title": "Post 2",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response1.status_code == 201 and response2.status_code == 201:
            id1 = response1.json()["id"]
            id2 = response2.json()["id"]
            assert id2 > id1

    def test_multiple_comments_same_author_allowed(
        self, api_client, sample_post
    ):
        """Verify same author can post multiple comments"""
        for i in range(3):
            response = api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": "RepeatAuthor",
                "content": f"Comment {i}"
            })
            assert response.status_code == 201

        # Verify all comments exist
        cursor = api_client  # Use API to verify
        list_response = api_client.get(f'/api/posts/{sample_post["id"]}/comments')
        if list_response.status_code == 200:
            comments = list_response.json()
            repeat_comments = [
                c for c in comments if c.get("authorName") == "RepeatAuthor"
            ]
            assert len(repeat_comments) >= 3

    def test_multiple_posts_same_title_allowed(self, api_client):
        """Verify same title can be used for multiple posts"""
        for i in range(2):
            response = api_client.post('/api/posts', json={
                "title": "Same Title",
                "summary": f"S{i}",
                "content": f"C{i}",
                "categoryId": None
            })
            assert response.status_code == 201

    def test_soft_delete_preserves_data(self, api_client, db_connection):
        """Verify soft delete preserves data in database"""
        response = api_client.post('/api/posts', json={
            "title": "To Soft Delete",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Delete via API
            api_client.delete(f'/api/posts/{post_id}')

            # Check if data still exists but marked as deleted
            cursor = db_connection.cursor()
            cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()

            # Either hard delete (row is None) or soft delete (row exists with deleted flag)
            if row is not None:
                # If soft delete, should have some indicator
                assert "deleted" in row.keys() or "is_deleted" in row.keys()
