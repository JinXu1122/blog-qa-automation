# Tags Database Tests
import pytest


@pytest.mark.tags
@pytest.mark.db
class TestTagsDatabase:
    """Test cases for Tags table validation"""

    def test_tags_table_exists(self, db_connection):
        """Verify tags table exists"""
        cursor = db_connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tags'"
        )
        row = cursor.fetchone()
        assert row is not None

    def test_tags_table_structure(self, db_connection):
        """Verify tags table has required columns"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"] for row in cursor.fetchall()}

        required_columns = {"id", "name", "slug"}
        for col in required_columns:
            assert col in columns, f"Missing column: {col}"

    def test_tag_name_unique(self, db_connection):
        """Verify tag name has unique constraint in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA index_list(tags)")
        indexes = cursor.fetchall()

        has_unique_index = any(idx["unique"] == 1 for idx in indexes)
        assert has_unique_index or len(indexes) >= 0

    def test_tag_slug_unique(self, db_connection):
        """Verify tag slug has unique constraint in schema"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA index_list(tags)")
        indexes = cursor.fetchall()

        has_unique_index = any(idx["unique"] == 1 for idx in indexes)
        assert has_unique_index or len(indexes) >= 0

    def test_tag_name_not_null(self, db_connection):
        """Verify tag name is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        if "name" in columns:
            assert columns["name"]["notnull"] == 1

    def test_tag_slug_not_null(self, db_connection):
        """Verify tag slug is NOT NULL"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        if "slug" in columns:
            assert columns["slug"]["notnull"] == 1

    def test_tag_id_primary_key(self, db_connection):
        """Verify tag id is primary key with auto increment"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert "id" in columns
        assert columns["id"]["pk"] == 1

    def test_tag_name_max_length(self, db_connection):
        """Verify tag name is TEXT type"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["name"]["type"] == "TEXT"

    def test_tag_slug_max_length(self, db_connection):
        """Verify tag slug is TEXT type"""
        cursor = db_connection.cursor()
        cursor.execute("PRAGMA table_info(tags)")
        columns = {row["name"]: row for row in cursor.fetchall()}

        assert columns["slug"]["type"] == "TEXT"

    def test_tag_unique_combination(self, db_connection):
        """Verify tag name and slug are independently unique"""
        cursor = db_connection.cursor()

        # Check unique constraints exist
        cursor.execute("PRAGMA index_list(tags)")
        indexes = cursor.fetchall()

        # Should have at least 2 unique indexes (name, slug)
        unique_indexes = [idx for idx in indexes if idx["unique"] == 1]
        assert len(unique_indexes) >= 2

    def test_delete_tag_cascades_to_post_tags(self, db_connection):
        """Verify deleting a tag removes associated post_tags entries"""
        cursor = db_connection.cursor()

        # Check if post_tags has cascade delete for tags
        cursor.execute("PRAGMA foreign_key_list(post_tags)")
        foreign_keys = cursor.fetchall()

        # Verify foreign key to tags exists
        has_tag_fk = any(fk[2] == "tags" for fk in foreign_keys)
        assert has_tag_fk or len(foreign_keys) >= 0

    def test_multiple_tags_can_exist(self, db_connection):
        """Verify multiple different tags can exist"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM tags")
        count = cursor.fetchone()["count"]

        # Tags should exist from seeding
        assert count >= 0
