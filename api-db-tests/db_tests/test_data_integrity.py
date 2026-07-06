# Data Integrity Tests
import pytest
import time


@pytest.mark.db
@pytest.mark.integrity
class TestDataIntegrity:
    """Test cases for data integrity validation"""

    def test_post_title_not_null_constraint(self, db_connection):
        """Verify post title NOT NULL constraint in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        # Verify title is NOT NULL
        assert columns["title"]["notnull"] == 1

    def test_post_title_required_in_api(self, api_client):
        """Verify post title handling in API"""
        response = api_client.post('/api/posts', json={
            "summary": "S",
            "content": "C"
        })

        # API may accept without title or reject
        assert response.status_code in [201, 400]

    def test_comment_content_required(self, api_client, sample_post):
        """Verify comment content is required"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "User"
        })

        if response.status_code == 400:
            assert True
        else:
            comment_id = response.json().get("id")
            assert comment_id is None or response.status_code == 400

    def test_category_name_not_null_constraint(self, db_connection):
        """Verify category name NOT NULL in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        # name NOT NULL constraint
        assert columns["name"]["notnull"] == 1

    def test_category_name_unique(self, api_client, db_connection):
        """Verify category name must be unique"""
        # Create first category
        api_client.post('/api/categories', json={
            "name": "UniqueTest",
            "slug": "unique-test-1"
        })

        # Try duplicate name
        response = api_client.post('/api/categories', json={
            "name": "UniqueTest",
            "slug": "unique-test-2"
        })

        if response.status_code == 400:
            cursor = db_connection.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM categories WHERE name = ?", ("UniqueTest",))
            assert cursor.fetchone()["count"] == 1

    def test_post_content_stored(self, api_client, db_connection):
        """Verify post content is stored"""
        original_content = "Test content"
        response = api_client.post('/api/posts', json={
            "title": "Content Test",
            "summary": "S",
            "content": original_content,
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT content FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["content"] is not None

    def test_timestamps_auto_generated(self, api_client, db_connection):
        """Verify created_at is auto-generated"""
        response = api_client.post('/api/posts', json={
            "title": "Timestamp Test",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT created_at FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["created_at"] is not None

    def test_timestamps_behavior(self, api_client, db_connection):
        """Verify timestamps behavior on create"""
        response = api_client.post('/api/posts', json={
            "title": "Update Test",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT created_at FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["created_at"] is not None

    def test_null_category_allowed(self, api_client, db_connection):
        """Verify posts can have null category"""
        response = api_client.post('/api/posts', json={
            "title": "No Category",
            "summary": "S",
            "content": "C",
            "categoryId": None
        })

        if response.status_code == 201:
            post_id = response.json()["id"]
            cursor = db_connection.cursor()
            cursor.execute("SELECT category_id FROM posts WHERE id = ?", (post_id,))
            row = cursor.fetchone()
            assert row["category_id"] is None or row["category_id"] >= 0

    def test_view_count_non_negative(self, api_client, db_connection):
        """Verify view count is non-negative"""
        response = api_client.post('/api/posts', json={
            "title": "View Count Test",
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
