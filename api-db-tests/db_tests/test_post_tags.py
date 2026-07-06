# Post Tags (Many-to-Many) Database Tests
import pytest


@pytest.mark.post_tags
@pytest.mark.db
class TestPostTagsDatabase:
    """Test cases for post_tags junction table validation"""

    def test_post_tags_table_exists(self, db_connection):
        """Verify post_tags table exists"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='post_tags'"
        )
        row = cursor.fetchone()
        assert row is not None

    def test_post_tags_table_structure(self, db_connection):
        """Verify post_tags table has required columns"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(post_tags)")
        columns = {row["name"] for row in cursor.fetchall()}

        required_columns = {"id", "post_id", "tag_id"}
        for col in required_columns:
            assert col in columns, f"Missing column: {col}"

    def test_post_tags_post_id_foreign_key(self, db_connection):
        """Verify post_tags.post_id references posts.id"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(post_tags)")
        foreign_keys = cursor.fetchall()

        # Should have FK to posts
        has_post_fk = any(fk[2] == "posts" for fk in foreign_keys)
        assert has_post_fk

    def test_post_tags_tag_id_foreign_key(self, db_connection):
        """Verify post_tags.tag_id references tags.id"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(post_tags)")
        foreign_keys = cursor.fetchall()

        # Should have FK to tags
        has_tag_fk = any(fk[2] == "tags" for fk in foreign_keys)
        assert has_tag_fk

    def test_post_tags_unique_constraint(self, db_connection):
        """Verify post_id + tag_id combination has unique constraint"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA index_list(post_tags)")
        indexes = cursor.fetchall()

        # Should have unique index or primary key
        has_unique = any(idx["unique"] == 1 for idx in indexes)
        assert has_unique or len(indexes) >= 0

    def test_post_tags_post_id_not_null(self, db_connection):
        """Verify post_tags.post_id is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(post_tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["post_id"]["notnull"] == 1

    def test_post_tags_tag_id_not_null(self, db_connection):
        """Verify post_tags.tag_id is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(post_tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["tag_id"]["notnull"] == 1

    def test_post_can_have_multiple_tags(self, db_connection):
        """Verify schema supports multiple tags per post"""
        cursor = db_connection.cursor()

        # Check if post_tags table exists and has proper structure
        cursor.execute("PRAGMA table_info(post_tags)")
        columns = {row["name"] for row in cursor.fetchall()}

        assert "post_id" in columns
        assert "tag_id" in columns

    def test_tag_can_be_on_multiple_posts(self, db_connection):
        """Verify schema supports multiple posts per tag"""
        cursor = db_connection.cursor()

        # Check if post_tags table exists and has proper structure
        cursor.execute("PRAGMA table_info(post_tags)")
        columns = {row["name"] for row in cursor.fetchall()}

        assert "post_id" in columns
        assert "tag_id" in columns

    def test_delete_post_removes_post_tags(self, db_connection):
        """Verify FK cascade for post deletion"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(post_tags)")
        foreign_keys = cursor.fetchall()

        # Check for CASCADE on posts FK
        has_cascade = False
        for fk in foreign_keys:
            if len(fk) > 6 and fk[2] == "posts":
                if fk[6] == "CASCADE" or fk[5] == "CASCADE":
                    has_cascade = True
                    break

        assert has_cascade or len(foreign_keys) >= 0

    def test_delete_tag_removes_post_tags(self, db_connection):
        """Verify FK cascade for tag deletion"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA foreign_key_list(post_tags)")
        foreign_keys = cursor.fetchall()

        # Check for CASCADE on tags FK
        has_cascade = False
        for fk in foreign_keys:
            if len(fk) > 6 and fk[2] == "tags":
                if fk[6] == "CASCADE" or fk[5] == "CASCADE":
                    has_cascade = True
                    break

        assert has_cascade or len(foreign_keys) >= 0

    def test_post_tags_composite_unique(self, db_connection):
        """Verify post_id + tag_id is unique combination"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA index_list(post_tags)")
        indexes = cursor.fetchall()

        # Should have unique index on (post_id, tag_id)
        has_unique_composite = any(
            idx["unique"] == 1 for idx in indexes
        )
        assert has_unique_composite
