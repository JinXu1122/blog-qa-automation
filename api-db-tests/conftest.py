# Pytest Configuration and Fixtures
import pytest
import requests
import sqlite3
import os

# Base URL for API tests - configurable via environment
BASE_URL = os.getenv("API_BASE_URL", "http://localhost:3000")
DB_PATH = os.getenv("DB_PATH", "./blog.db")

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

@pytest.fixture
def db_connection():
    """Direct database connection for validation"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    yield conn
    conn.close()

@pytest.fixture
def sample_category(api_client, db_connection):
    """Create a sample category and return its data"""
    response = api_client.post('/api/categories', json={
        "name": "Test Category",
        "slug": "test-category"
    })
    category = response.json()

    # Verify in database
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM categories WHERE id = ?", (category["id"],))
    row = cursor.fetchone()
    assert row is not None

    return category

@pytest.fixture
def sample_comment(api_client, sample_post):
    """Create a sample comment and return its data"""
    response = api_client.post('/api/comments', json={
        "postId": sample_post["id"],
        "authorName": "Test User",
        "content": "Test comment content"
    })
    return response.json()
