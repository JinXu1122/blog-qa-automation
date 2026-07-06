# Categories API Tests
import pytest

@pytest.mark.categories
@pytest.mark.api
class TestCategoriesAPI:
    """Test cases for Categories API endpoints"""

    def test_get_categories_returns_list(self, api_client):
        """GET /api/categories returns list of categories"""
        response = api_client.get('/api/categories')
        assert response.status_code == 200
        categories = response.json()
        assert isinstance(categories, list)
        assert len(categories) >= 3  # Default: Tech, Life, Thoughts

    def test_categories_have_required_fields(self, api_client):
        """Each category has id, name, and slug"""
        response = api_client.get('/api/categories')
        categories = response.json()

        for category in categories:
            assert "id" in category
            assert "name" in category
            assert "slug" in category

    def test_default_categories(self, api_client):
        """Default categories are Tech, Life, Thoughts"""
        response = api_client.get('/api/categories')
        categories = response.json()

        names = [c["name"] for c in categories]
        assert "Tech" in names
        assert "Life" in names
        assert "Thoughts" in names
