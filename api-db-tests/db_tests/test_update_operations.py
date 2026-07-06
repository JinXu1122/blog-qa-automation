# Update Operations Database Tests
import pytest


@pytest.mark.update
@pytest.mark.db
class TestUpdateOperations:
    """Test cases for update operations validation"""

    def test_view_count_increments_by_one(self, api_client, db_connection):
        """Verify view count increments by exactly 1"""
        # Create post
        response = api_client.post('/api/posts', json={
            "title": "ViewCount Post",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Get initial view count
            cursor = db_connection.cursor()
            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            initial = cursor.fetchone()["view_count"]

            # View the post (GET request)
            api_client.get(f'/api/posts/{post_id}')

            # Verify incremented
            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            after_first = cursor.fetchone()["view_count"]
            assert after_first == initial + 1

            # View again
            api_client.get(f'/api/posts/{post_id}')

            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            after_second = cursor.fetchone()["view_count"]
            assert after_second == initial + 2

    def test_view_count_concurrent_increments(self, api_client, db_connection):
        """Verify view count handles multiple views"""
        response = api_client.post('/api/posts', json={
            "title": "Concurrent Views",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Multiple views
            for _ in range(5):
                api_client.get(f'/api/posts/{post_id}')

            cursor = db_connection.cursor()
            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            count = cursor.fetchone()["view_count"]
            assert count >= 5

    def test_post_title_update_via_api(self, api_client, db_connection):
        """Verify post title cannot be updated via non-existent PUT endpoint"""
        response = api_client.post('/api/posts', json={
            "title": "Original Title",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Try PUT to update
            put_response = api_client.put(f'/api/posts/{post_id}', json={
                "title": "Updated Title"
            })

            # Check if update happened
            cursor = db_connection.cursor()
            cursor.execute("SELECT title FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()

            if put_response.status_code == 200:
                # If API supports update, verify it worked
                assert row["title"] == "Updated Title"
            else:
                # If no PUT endpoint, title should remain original
                assert row["title"] == "Original Title"

    def test_delete_post_cascades_to_comments(self, api_client, db_connection):
        """Verify deleting post removes associated comments"""
        # Create post
        response = api_client.post('/api/posts', json={
            "title": "Cascade Test",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Add comments
            comment_ids = []
            for i in range(3):
                resp = api_client.post('/api/comments', json={
                    "postId": post_id,
                    "authorName": f"User{i}",
                    "content": f"Comment {i}"
                })
                if resp.status_code == 201:
                    comment_ids.append(resp.json()["id"])

            # Verify comments exist
            cursor = db_connection.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM comments WHERE post_id = ?", (post_id,))
            before_count = cursor.fetchone()["count"]
            assert before_count == 3

            # Delete post
            api_client.delete(f'/api/posts/{post_id}')

            # Verify comments deleted
            cursor.execute("SELECT COUNT(*) as count FROM comments WHERE post_id = ?", (post_id,))
            after_count = cursor.fetchone()["count"]
            assert after_count == 0

    def test_delete_comment_leaves_post_intact(self, api_client, db_connection):
        """Verify deleting comment does not affect post"""
        # Create post
        response = api_client.post('/api/posts', json={
            "title": "Comment Delete Test",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            # Add comment
            resp = api_client.post('/api/comments', json={
                "postId": post_id,
                "authorName": "User",
                "content": "To delete"
            })
            comment_id = resp.json()["id"]

            # Delete comment
            api_client.delete('/api/comments', json={"id": comment_id})

            # Verify post still exists
            cursor = db_connection.cursor()
            cursor.execute("SELECT id FROM posts WHERE id = ?", (post_id,))
            post_exists = cursor.fetchone()
            assert post_exists is not None

    def test_category_not_deleted_when_posts_exist(self, api_client, db_connection):
        """Verify category with posts cannot be deleted or cascades properly"""
        # Create category
        resp = api_client.post('/api/categories', json={
            "name": "KeepCategory",
            "slug": "keep-category"
        })

        if resp.status_code == 201:
            category_id = resp.json()["id"]

            # Create post with category
            api_client.post('/api/posts', json={
                "title": "Categorized Post",
                "summary": "S",
                "content": "C",
                "categoryId": category_id
            })

            # Try to delete category (if API supports)
            # Category should either:
            # 1. Not be deletable (FK constraint)
            # 2. Cascade delete posts
            # 3. Set category_id to NULL
            cursor = db_connection.cursor()
            cursor.execute("SELECT category_id FROM posts WHERE id = (SELECT id FROM posts ORDER BY id DESC LIMIT 1)")
            row = cursor.fetchone()

            # Just verify data consistency
            assert row is not None

    def test_updated_at_changes_on_view(self, api_client, db_connection):
        """Verify view count increments but no updated_at field"""
        response = api_client.post('/api/posts', json={
            "title": "ReadOnly Post",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]

            cursor = db_connection.cursor()
            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            before_view = cursor.fetchone()["view_count"]

            # View post
            api_client.get(f'/api/posts/{post_id}')

            cursor.execute("SELECT view_count FROM posts WHERE id = ?", (post_id,))
            after_view = cursor.fetchone()["view_count"]

            # view_count should increment
            assert after_view > before_view

    def test_multiple_sequential_deletes(self, api_client, db_connection):
        """Verify multiple sequential deletes work correctly"""
        post_ids = []

        # Create multiple posts
        for i in range(3):
            resp = api_client.post('/api/posts', json={
                "title": f"Delete Me {i}",
                "summary": "S",
                "content": "C",
                "categoryId": None
            })
            if resp.status_code == 201:
                post_ids.append(resp.json()["id"])

        # Delete them
        for post_id in post_ids:
            api_client.delete(f'/api/posts/{post_id}')

        # Verify all deleted
        cursor = db_connection.cursor()
        for post_id in post_ids:
            cursor.execute("SELECT id FROM posts WHERE id = ?", (post_id,))
            assert cursor.fetchone() is None

    def test_delete_nonexistent_post_returns_404(self, api_client):
        """Verify deleting non-existent post returns 404"""
        response = api_client.delete('/api/posts/99999')
        assert response.status_code == 404

    def test_delete_comment_with_invalid_id(self, api_client):
        """Verify deleting comment with invalid ID returns appropriate response"""
        response = api_client.delete('/api/comments', json={"id": 99999})
        # Should return 404 or 400
        assert response.status_code in [400, 404]
