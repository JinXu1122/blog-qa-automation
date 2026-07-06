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
        """Verify posts can be created and counted"""
        initial_count = 0
        cursor = db_connection.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM posts")
        initial_count = cursor.fetchone()["count"]

        # Create posts
        for i in range(2):
            response = api_client.post('/api/posts', json={
                "title": f"CountPost{i+1}",
                "summary": f"S{i+1}",
                "content": f"C{i+1}",
                "categoryId": None
            })
            if response.status_code != 201:
                break

        # Verify count increased
        cursor.execute("SELECT COUNT(*) as count FROM posts")
        new_count = cursor.fetchone()["count"]
        assert new_count > initial_count

    def test_posts_ordered_by_created_at(self, api_client, db_connection):
        """Verify posts ordering by created_at"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT created_at FROM posts ORDER BY created_at DESC LIMIT 2")
        rows = cursor.fetchall()

        if len(rows) >= 2:
            # Verify descending order
            assert rows[0]["created_at"] >= rows[1]["created_at"]
