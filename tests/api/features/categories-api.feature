@api @categories
Feature: Categories API

  Scenario: GET /api/categories returns all categories
    When I send a GET request to "/api/categories"
    Then the response status should be 200
    And the response body should have at least 1 item
    And each category should have "id" and "name" and "slug" fields
