# Pytest Configuration and Fixtures
import pytest
import requests
import os

# Base URL for API tests - configurable via environment
BASE_URL = os.getenv("API_BASE_URL", "http://localhost:3000")

@pytest.fixture(scope="session")
def base_url():
    """Base URL for API requests"""
    return BASE_URL

@pytest.fixture
def api_client(base_url):
    """HTTP client for API requests"""
    class APIClient:
        def __init__(self, base_url):
            self.base_url = base_url
            self.session = requests.Session()

        def get(self, endpoint, **kwargs):
            return self.session.get(f"{self.base_url}{endpoint}", **kwargs)

        def post(self, endpoint, **kwargs):
            return self.session.post(f"{self.base_url}{endpoint}", **kwargs)

        def delete(self, endpoint, **kwargs):
            return self.session.delete(f"{self.base_url}{endpoint}", **kwargs)

        def put(self, endpoint, **kwargs):
            return self.session.put(f"{self.base_url}{endpoint}", **kwargs)

        def patch(self, endpoint, **kwargs):
            return self.session.patch(f"{self.base_url}{endpoint}", **kwargs)

    return APIClient(base_url)

@pytest.fixture(autouse=True)
def cleanup_db(base_url):
    """Clean up database before each test via API"""
    requests.post(f"{base_url}/api/test/cleanup")
    yield

@pytest.fixture
def sample_post(api_client):
    """Create a sample post and return its data"""
    response = api_client.post('/api/posts', json={
        "title": "Sample Post",
        "summary": "Sample Summary",
        "content": "Sample Content",
        "categoryId": None
    })
    return response.json()
