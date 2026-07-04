@api @posts
Feature: Posts API

  Background:
    Given the database is clean

  Scenario: GET /api/posts returns empty array initially
    When I send a GET request to "/api/posts"
    Then the response status should be 200
    And the response body should be an empty array

  Scenario: POST /api/posts creates a new post
    When I send a POST request to "/api/posts" with body:
      | field      | value           |
      | title      | Test Post       |
      | summary    | Test Summary    |
      | content    | Test Content    |
      | categoryId | null            |
    Then the response status should be 201
    And the response should contain:
      | field      | value        |
      | title      | Test Post    |
      | summary    | Test Summary |
      | content    | Test Content |
      | categoryId | null         |
      | viewCount  | 0            |

  Scenario: POST /api/posts with category
    When I send a POST request to "/api/posts" with body:
      | field      | value     |
      | title      | Tech Post |
      | summary    | Summary   |
      | content    | Content   |
      | categoryId | 1         |
    Then the response status should be 201
    And the response should contain:
      | field      | value |
      | categoryId | 1     |

  Scenario: POST /api/posts missing required fields returns 400
    When I send a POST request to "/api/posts" with body:
      | field | value        |
      | title | Missing Data |
    Then the response status should be 400

  Scenario: GET /api/posts returns all posts after creation
    Given I send a POST request to "/api/posts" with body:
      | field      | value  |
      | title      | Post 1 |
      | summary    | S1     |
      | content    | C1     |
      | categoryId | null   |
    And I send a POST request to "/api/posts" with body:
      | field      | value  |
      | title      | Post 2 |
      | summary    | S2     |
      | content    | C2     |
      | categoryId | null   |
    When I send a GET request to "/api/posts"
    Then the response status should be 200
    And the response body should have 2 items

  Scenario: GET /api/posts with search query
    Given I send a POST request to "/api/posts" with body:
      | field      | value            |
      | title      | JavaScript Guide |
      | summary    | JS               |
      | content    | Content          |
      | categoryId | null             |
    And I send a POST request to "/api/posts" with body:
      | field      | value           |
      | title      | Python Tutorial |
      | summary    | Py              |
      | content    | Content         |
      | categoryId | null            |
    When I send a GET request to "/api/posts?q=JavaScript"
    Then the response status should be 200
    And the response body should have 1 item
    And the first item should have "title" containing "JavaScript"

  Scenario: GET /api/posts/:id returns specific post
    Given I send a POST request to "/api/posts" with body:
      | field      | value         |
      | title      | Specific Post |
      | summary    | Summary       |
      | content    | Content       |
      | categoryId | null          |
    When I send a GET request to "/api/posts/{response.id}"
    Then the response status should be 200
    And the response should contain:
      | field | value         |
      | title | Specific Post |

  Scenario: DELETE /api/posts/:id removes post
    Given I send a POST request to "/api/posts" with body:
      | field      | value      |
      | title      | To Delete  |
      | summary    | Summary    |
      | content    | Content    |
      | categoryId | null       |
    When I send a DELETE request to "/api/posts/{response.id}"
    Then the response status should be 200

  Scenario: Posts are ordered by createdAt descending
    Given I send a POST request to "/api/posts" with body:
      | field      | value      |
      | title      | First Post |
      | summary    | S          |
      | content    | C          |
      | categoryId | null       |
    And I wait for 1 second
    And I send a POST request to "/api/posts" with body:
      | field      | value       |
      | title      | Second Post |
      | summary    | S           |
      | content    | C           |
      | categoryId | null        |
    When I send a GET request to "/api/posts"
    Then the first item should have "title" equal to "Second Post"
    And the second item should have "title" equal to "First Post"
