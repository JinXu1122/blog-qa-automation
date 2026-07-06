# Categories Database Tests
import pytest

@pytest.mark.categories
@pytest.mark.db
class TestCategoriesDatabase:
    """Test cases for Categories database validation"""

    def test_default_categories_exist(self, db_connection):
        """Verify default categories exist in database"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM categories")
        row = cursor.fetchone()

        assert row["count"] >= 3

    def test_default_categories_tech_life_thoughts(self, db_connection):
        """Verify Tech, Life, Thoughts categories exist"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT name FROM categories")
        rows = cursor.fetchall()

        names = [row["name"] for row in rows]
        assert "Tech" in names
        assert "Life" in names
        assert "Thoughts" in names

    def test_category_structure(self, db_connection):
        """Verify category has required fields"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT * FROM categories LIMIT 1")
        row = cursor.fetchone()

        assert "id" in row.keys()
        assert "name" in row.keys()
        assert "slug" in row.keys()

    def test_category_unique_names(self, db_connection):
        """Verify category names are unique"""
        cursor = db_connection.cursor()
        cursor.execute("SELECT name, COUNT(*) as count FROM categories GROUP BY name")
        rows = cursor.fetchall()

        for row in rows:
            assert row["count"] == 1
