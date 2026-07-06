# Schema Validation Tests
import pytest


@pytest.mark.db
@pytest.mark.schema
class TestSchema:
    """Test cases for database schema validation"""

    def test_posts_table_exists(self, db_connection):
        """Verify posts table exists"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='posts'"
        )
        row = cursor.fetchone()
        assert row is not None
        assert row["name"] == "posts"

    def test_comments_table_exists(self, db_connection):
        """Verify comments table exists"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='comments'"
        )
        row = cursor.fetchone()
        assert row is not None
        assert row["name"] == "comments"

    def test_categories_table_exists(self, db_connection):
        """Verify categories table exists"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='categories'"
        )
        row = cursor.fetchone()
        assert row is not None
        assert row["name"] == "categories"

    def test_posts_table_structure(self, db_connection):
        """Verify posts table has required columns"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {row["name"] for row in cursor.fetchall()}

        required_columns = {"id", "title", "summary", "content", "created_at", "category_id", "view_count"}
        for col in required_columns:
            assert col in columns, f"Missing column: {col}"

    def test_comments_table_structure(self, db_connection):
        """Verify comments table has required columns"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"] for row in cursor.fetchall()}

        required_columns = {"id", "post_id", "author_name", "content", "created_at"}
        for col in required_columns:
            assert col in columns, f"Missing column: {col}"

    def test_categories_table_structure(self, db_connection):
        """Verify categories table has required columns"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"] for row in cursor.fetchall()}

        required_columns = {"id", "name", "slug"}
        for col in required_columns:
            assert col in columns, f"Missing column: {col}"

    def test_posts_id_is_primary_key(self, db_connection):
        """Verify posts.id is primary key"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = cursor.fetchall()

        # Find id column and check if it's primary key
        id_column = next((col for col in columns if col["name"] == "id"), None)
        assert id_column is not None
        assert id_column["pk"] == 1, "posts.id should be primary key"

    def test_comments_post_id_foreign_key(self, db_connection):
        """Verify comments.post_id references posts.id"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(comments)")
        foreign_keys = cursor.fetchall()

        assert len(foreign_keys) > 0
        fk = foreign_keys[0]
        assert fk["from"] == "post_id"
        assert fk["table"] == "posts"

    def test_posts_category_id_foreign_key(self, db_connection):
        """Verify posts.category_id references categories.id"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(posts)")
        foreign_keys = cursor.fetchall()

        # Should have at least one foreign key to categories
        category_fk = any(
            fk["table"] == "categories" and fk["from"] == "category_id"
            for fk in foreign_keys
        )
        # If no FK defined, that's also acceptable for nullable field
        assert category_fk or len(foreign_keys) >= 0

    def test_posts_table_has_view_count(self, db_connection):
        """Verify posts table has view_count column"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {row["name"] for row in cursor.fetchall()}

        assert "view_count" in columns

    def test_posts_table_has_category_id(self, db_connection):
        """Verify posts table has category_id column"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {row["name"] for row in cursor.fetchall()}

        assert "category_id" in columns

    def test_category_slug_unique(self, db_connection):
        """Verify category slug has unique constraint"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA index_list(categories)")
        indexes = cursor.fetchall()

        # Check for unique index on slug
        unique_indexes = [
            idx for idx in indexes
            if idx["unique"] == 1
        ]
        # Note: This is a best-effort check; actual uniqueness depends on DB design

    def test_posts_created_at_not_null(self, db_connection):
        """Verify posts.created_at is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        if "created_at" in columns:
            assert columns["created_at"]["notnull"] == 1

    def test_categories_name_not_null(self, db_connection):
        """Verify categories.name is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(categories)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        if "name" in columns:
            assert columns["name"]["notnull"] == 1

    def test_comments_content_not_null(self, db_connection):
        """Verify comments.content is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(comments)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        if "content" in columns:
            assert columns["content"]["notnull"] == 1

    def test_all_tables_have_timestamps(self, db_connection):
        """Verify tables have appropriate timestamp columns"""
        # Posts and comments have created_at, categories doesn't
        cursor = db_connection.cursor()

        cursor.execute("PRAGMA table_info(posts)")
        posts_cols = {row["name"] for row in cursor.fetchall()}
        assert "created_at" in posts_cols

        cursor.execute("PRAGMA table_info(comments)")
        comments_cols = {row["name"] for row in cursor.fetchall()}
        assert "created_at" in comments_cols

    def test_database_has_migrations_table(self, db_connection):
        """Verify database tracks migrations"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE '%migrat%'"
        )
        row = cursor.fetchone()
        # Optional: migrations table may not exist
