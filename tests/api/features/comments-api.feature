@api @comments
Feature: Comments API

  Background:
    Given the database is clean
    And I send a POST request to "/api/posts" with body:
      | field      | value            |
      | title      | Post for Comment |
      | summary    | Test Summary     |
      | content    | Test Content     |
      | categoryId | null             |

  Scenario: POST /api/comments creates a comment
    When I send a POST request to "/api/comments" with body:
      | field       | value       |
      | postId      | {postId}    |
      | authorName  | John        |
      | content     | Great post! |
    Then the response status should be 201
    And the response should contain:
      | field       | value       |
      | authorName  | John        |
      | content     | Great post!|
      | postId      | {postId}   |

  Scenario: POST /api/comments missing fields returns 400
    When I send a POST request to "/api/comments" with body:
      | field    | value |
      | postId   | 1     |
      | content  | Test  |
    Then the response status should be 400

  Scenario: DELETE /api/comments removes comment
    Given I send a POST request to "/api/comments" with body:
      | field       | value        |
      | postId      | {postId}    |
      | authorName  | User        |
      | content     | To delete   |
    When I send a DELETE request to "/api/comments" with body:
      | field | value       |
      | id    | {commentId} |
    Then the response status should be 200

  Scenario: DELETE /api/comments with non-existent id returns 404
    When I send a DELETE request to "/api/comments" with body:
      | field | value   |
      | id    | 99999   |
    Then the response status should be 404
