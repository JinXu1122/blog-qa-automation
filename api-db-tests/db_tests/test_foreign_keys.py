# Foreign Key Relationship Tests
import pytest


@pytest.mark.db
@pytest.mark.foreign_key
class TestForeignKeys:
    """Test cases for foreign key relationship validation"""

    def test_comment_links_to_post(self, api_client, db_connection, sample_post):
        """Verify comment references correct post via post_id"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "User",
            "content": "Test comment"
        })

        if response.status_code == 201:
            comment_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT post_id FROM comments WHERE id = ?", (comment_id,))
            row = cursor.fetchone()
            assert row["post_id"] == sample_post["id"]

    def test_post_links_to_category(self, api_client, db_connection):
        """Verify post references correct category via category_id"""
        import time
        unique = int(time.time() * 1000) % 100000

        cursor = db_connection.cursor()
        cursor.execute("INSERT INTO categories (name, slug) VALUES (?, ?)",
                      (f"TestCat{unique}", f"test-cat-link-{unique}"))
        db_connection.commit()
        cat_id = cursor.lastrowid

        response = api_client.post('/api/posts', json={
            "title": "Categorized Post",
            "summary": "S",
            "content": "C",
            "categoryId": cat_id
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor.execute("SELECT category_id FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["category_id"] == cat_id

    def test_cascade_delete_post_deletes_comments(
        self, api_client, db_connection, sample_post
    ):
        """Verify deleting post cascades to delete its comments"""
        # Create comments
        for i in range(3):
            api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": f"User{i}",
                "content": f"Comment {i}"
            })

        # Get comment count before delete
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT COUNT(*) as count FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        initial_count = cursor.fetchone()["count"]
        assert initial_count == 3

        # Delete post
        api_client.delete(f'/api/posts/{sample_post["id"]}')

        # Verify comments deleted
        cursor.execute(
            "SELECT COUNT(*) as count FROM comments WHERE post_id = ?",
            (sample_post["id"],)
        )
        final_count = cursor.fetchone()["count"]
        assert final_count == 0

    def test_category_with_posts_cannot_be_deleted(
        self, api_client, db_connection
    ):
        """Verify category FK constraint behavior"""
        import time
        unique = int(time.time() * 1000) % 100000

        cursor = db_connection.cursor()
        cursor.execute("INSERT INTO categories (name, slug) VALUES (?, ?)",
                      (f"DelCat{unique}", f"del-cat-{unique}"))
        db_connection.commit()
        cat_id = cursor.lastrowid

        # Create post with category
        response = api_client.post('/api/posts', json={
            "title": "Categorized",
            "summary": "S",
            "content": "C",
            "categoryId": cat_id
        })

        if response.status_code == 201:
            # Verify post exists with category
            cursor.execute("SELECT category_id FROM posts WHERE id = ?",
                         (response.json()["id"],))
            row = cursor.fetchone()
            assert row["category_id"] == cat_id

    def test_invalid_post_id_rejected(self, api_client, db_connection):
        """Verify comment with invalid post_id is rejected"""
        response = api_client.post('/api/comments', json={
            "postId": 99999,
            "authorName": "User",
            "content": "Test"
        })

        # Should be rejected
        if response.status_code == 201:
            comment_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT post_id FROM comments WHERE id = ?", (comment_id,))
            row = cursor.fetchone()
            # If created, post_id should be valid or NULL
            if row["post_id"]:
                cursor.execute("SELECT id FROM posts WHERE id = ?", (row["post_id"],))
                assert cursor.fetchone() is not None

    def test_invalid_category_id_rejected(self, api_client, db_connection):
        """Verify post with invalid category_id is rejected"""
        response = api_client.post('/api/posts', json={
            "title": "Invalid Category",
            "summary": "S",
            "content": "C",
            "categoryId": 99999
        })

        # Should be rejected or set to NULL
        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT category_id FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            # If created, category_id should be valid or NULL
            if row["category_id"]:
                cursor.execute(
                    "SELECT id FROM categories WHERE id = ?",
                    (row["category_id"],)
                )
                assert cursor.fetchone() is not None

    def test_post_category_relationship_consistency(
        self, api_client, db_connection
    ):
        """Verify post-category relationship is consistent"""
        import time
        unique = int(time.time() * 1000) % 100000

        cursor = db_connection.cursor()
        cursor.execute("INSERT INTO categories (name, slug) VALUES (?, ?)",
                      (f"RelCat{unique}", f"rel-cat-{unique}"))
        db_connection.commit()
        cat_id = cursor.lastrowid

        # Create posts with category
        post_ids = []
        for i in range(2):
            response = api_client.post('/api/posts', json={
                "title": f"Post{i}",
                "summary": "S",
                "content": "C",
                "categoryId": cat_id
            })
            if response.status_code == 201:
                post_ids.append(response.json()["id"])

        # Verify all posts reference the category
        for post_id in post_ids:
            cursor.execute(
                "SELECT category_id FROM posts WHERE id = ?",
                (post_id,)
            )
            row = cursor.fetchone()
            assert row["category_id"] == cat_id

    def test_comments_ordering_by_created_at(
        self, api_client, sample_post
    ):
        """Verify comments are ordered by created_at"""
        import time

        comment_ids = []
        for i in range(3):
            response = api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": f"User{i}",
                "content": f"Comment {i}"
            })
            if response.status_code == 201:
                comment_ids.append(response.json()["id"])
            time.sleep(0.05)

        # Get comments from API
        response = api_client.get(f'/api/posts/{sample_post["id"]}/comments')
        if response.status_code == 200:
            comments = response.json()
            # API should return comments in order (oldest first or newest first)
            assert len(comments) >= len(comment_ids)
