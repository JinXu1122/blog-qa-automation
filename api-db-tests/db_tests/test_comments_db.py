# Comments Database Tests
import pytest

@pytest.mark.comments
@pytest.mark.db
class TestCommentsDatabase:
    """Test cases for Comments database validation"""

    def test_comment_stored_in_database(self, api_client, db_connection, sample_post):
        """Verify comment is created in database via API"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "John",
            "content": "Great post!"
        })
        comment_id = response.json()["id"]

        cursor = db_connection.cursor()
        cursor.execute("SELECT * FROM comments WHERE id = ?", (comment_id,))
        row = cursor.fetchone()

        assert row is not None
        assert row["author_name"] == "John"
        assert row["content"] == "Great post!"
        assert row["post_id"] == sample_post["id"]

    def test_comment_deleted_from_database(self, api_client, db_connection, sample_post):
        """Verify comment is deleted from database via API"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "User",
            "content": "To delete"
        })
        comment_id = response.json()["id"]

        api_client.delete('/api/comments', json={"id": comment_id})

        cursor = db_connection.cursor()
        cursor.execute("SELECT * FROM comments WHERE id = ?", (comment_id,))
        row = cursor.fetchone()

        assert row is None

    def test_comment_count_for_post(self, api_client, db_connection, sample_post):
        """Verify comment count is correct for a post"""
        # Create 3 comments
        for i in range(3):
            api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": f"User{i+1}",
                "content": f"Comment {i+1}"
            })

        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT COUNT(*) as count FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        row = cursor.fetchone()

        assert row["count"] >= 3

    def test_comments_include_author_and_content(self, api_client, db_connection, sample_post):
        """Verify comments store correct author and content"""
        api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "Alice",
            "content": "First comment"
        })

        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT author_name, content FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        row = cursor.fetchone()

        assert row["author_name"] == "Alice"
        assert row["content"] == "First comment"

    def test_comment_author_name_not_null(self, db_connection):
        """Verify comment author_name is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["author_name"]["notnull"] == 1

    def test_comment_content_not_null(self, db_connection):
        """Verify comment content is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["content"]["notnull"] == 1

    def test_comment_post_id_not_null(self, db_connection):
        """Verify comment post_id is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["post_id"]["notnull"] == 1

    def test_comment_author_name_type(self, db_connection):
        """Verify comment author_name is TEXT type"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["author_name"]["type"] == "TEXT"

    def test_comment_cascade_delete_from_post(self, api_client, db_connection, sample_post):
        """Verify deleting post cascades to delete its comments"""
        # Create comments
        for i in range(3):
            api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": f"CascadeUser{i}",
                "content": f"Cascade comment {i}"
            })

        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT COUNT(*) as count FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        initial_count = cursor.fetchone()["count"]
        assert initial_count >= 3

        # Delete post
        api_client.delete(f'/api/posts/{sample_post["id"]}')

        # Verify comments deleted
        cursor.execute(
            "SELECT COUNT(*) as count FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        final_count = cursor.fetchone()["count"]
        assert final_count == 0
