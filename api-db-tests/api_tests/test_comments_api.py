# Comments API Tests
import pytest

@pytest.mark.comments
@pytest.mark.api
class TestCommentsAPI:
    """Test cases for Comments API endpoints"""

    def test_post_comment_creates_comment(self, api_client, sample_post):
        """POST /api/comments creates a comment"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "John",
            "content": "Great post!"
        })
        assert response.status_code == 201
        data = response.json()
        assert data["authorName"] == "John"
        assert data["content"] == "Great post!"
        assert data["postId"] == sample_post["id"]
        assert "id" in data

    def test_post_comment_missing_fields(self, api_client, sample_post):
        """POST /api/comments returns 400 for missing fields"""
        response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "content": "Great post!"
        })
        assert response.status_code == 400

    def test_delete_comment(self, api_client, sample_post):
        """DELETE /api/comments removes comment"""
        # Create comment
        create_response = api_client.post('/api/comments', json={
            "postId": sample_post["id"],
            "authorName": "User",
            "content": "To delete"
        })
        comment_id = create_response.json()["id"]

        # Delete comment
        response = api_client.delete('/api/comments', json={"id": comment_id})
        assert response.status_code == 200

    def test_delete_nonexistent_comment(self, api_client):
        """DELETE /api/comments returns 404 for non-existent comment"""
        response = api_client.delete('/api/comments', json={"id": 99999})
        assert response.status_code == 404

    def test_multiple_comments_count(self, api_client, sample_post):
        """Multiple comments can be created for a post"""
        for i in range(3):
            api_client.post('/api/comments', json={
                "postId": sample_post["id"],
                "authorName": f"User{i+1}",
                "content": f"Comment {i+1}"
            })

        # Get post to verify comments
        response = api_client.get(f'/api/posts/{sample_post["id"]}')
        assert response.status_code == 200
        assert len(response.json()["comments"]) == 3
