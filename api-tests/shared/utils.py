# Shared utilities for pytest tests
import os

def get_base_url():
    """Get base URL from environment or use default"""
    return os.getenv("API_BASE_URL", "http://localhost:3000")

def get_db_path():
    """Get database path from environment or use default"""
    default_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "..", "blogProj", "blog.db"
    )
    return os.getenv("DB_PATH", default_path)
