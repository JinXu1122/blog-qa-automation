# Posts Database Tests
import pytest

@pytest.mark.posts
@pytest.mark.db
class TestPostsDatabase:
    """Test cases for Posts database validation"""

    def test_post_stored_in_database(self, api_client, db_connection):
        """Verify post is created in database via API"""
        response = api_client.post('/api/posts', json={
            "title": "DB Test Post",
            "summary": "DB Summary",
            "content": "DB Content",
            "categoryId": None
        })
        post_id = response.json()["id"]

        # Query database directly
        cursor = db_connection.cursor()
        cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        row = cursor.fetchone()

        assert row is not None
        assert row["title"] == "DB Test Post"
        assert row["summary"] == "DB Summary"
        assert row["content"] == "DB Content"
        assert row["category_id"] is None
        assert row["view_count"] == 0

    def test_post_deleted_from_database(self, api_client, db_connection):
        """Verify post is deleted from database via API"""
        response = api_client.post('/api/posts', json={
            "title": "To Delete",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })
        post_id = response.json()["id"]

        # Delete via API
        api_client.delete(f'/api/posts/{post_id}')

        # Verify deleted from database
        cursor = db_connection.cursor()
        cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        row = cursor.fetchone()

        assert row is None

    def test_view_count_incremented(self, api_client, db_connection):
        """Verify view count is incremented in database"""
        response = api_client.post('/api/posts', json={
            "title": "View Counter",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })
        post_id = response.json()["id"]

        # View the post
        api_client.get(f'/api/posts/{post_id}')

        # Check database
        cursor = db_connection.cursor()
        cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
        row = cursor.fetchone()

        assert row["view_count"] == 1

    def test_post_with_category_stored(self, api_client, db_connection):
        """Verify post with category is stored correctly"""
        response = api_client.post('/api/posts', json={
            "title": "Tech Post",
            "summary": "S",
            "content": "C",
            "categoryId": 1
        })
        post_id = response.json()["id"]

        cursor = db_connection.cursor()
        cursor.execute("SELECT category_id FROM posts WHERE id = ?", (post_id,))
        row = cursor.fetchone()

        assert row["category_id"] == 1

    def test_multiple_posts_count(self, api_client, db_connection):
        """Verify multiple posts are counted correctly"""
        for i in range(3):
            api_client.post('/api/posts', json={
                "title": f"Post {i+1}",
                "summary": f"S{i+1}",
                "content": f"C{i+1}",
                "categoryId": None
            })

        cursor = db_connection.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM posts")
        row = cursor.fetchone()

        assert row["count"] == 3

    def test_posts_ordered_by_created_at(self, api_client, db_connection):
        """Verify posts are ordered by created_at descending"""
        import time

        api_client.post('/api/posts', json={
            "title": "First",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })
        time.sleep(0.1)
        api_client.post('/api/posts', json={
            "title": "Second",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        cursor = db_connection.cursor()
        cursor.execute("SELECT title FROM posts ORDER BY created_at DESC")
        rows = cursor.fetchall()

        assert rows[0]["title"] == "Second"
        assert rows[1]["title"] == "First"
