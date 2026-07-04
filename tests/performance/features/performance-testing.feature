@performance
Feature: Performance Testing

  @performance @home-page
  Scenario: TC-019 - Home page loads within acceptable time
    Given there are 10 test posts seeded
    When I navigate to the home page
    And I wait for network idle
    Then the page load time should be less than 3 seconds

  @performance @search
  Scenario: TC-020 - Search response time is acceptable
    Given there is a test post with title "Performance Search Test"
    When I search for "Performance"
    And I wait for network idle
    Then the search response time should be less than 3 seconds

  @performance @category
  Scenario: TC-021 - Category filter response time is acceptable
    Given there is a "Tech" post with title "Performance Category Test"
    When I click on category "Tech"
    And I wait for network idle
    Then the filter response time should be less than 3 seconds

  @performance @large-dataset
  Scenario: TC-022 - Performance with large dataset (100 posts)
    Given the database is clean
    And there are 100 test posts seeded
    When I navigate to the home page
    And I wait for network idle
    Then the page load time should be less than 5 seconds
    And I should see exactly 100 posts displayed

  @performance @api
  Scenario: TC-023 - API response time consistency
    When I make 10 sequential API requests to /api/posts
    Then the average response time should be less than 500ms
    And the maximum response time should be less than 1000ms

  @performance @navigation
  Scenario: TC-024 - Navigation performance between pages
    Given there is a test post with title "Navigation Test Post"
    When I click on the post "Navigation Test Post"
    And I wait for network idle
    Then the navigation time should be less than 3 seconds

  @performance @search @large-dataset
  Scenario: TC-025 - Search with large dataset performance
    Given there are 50 posts seeded with "SearchPerf" in the title
    When I search for "SearchPerf"
    And I wait for network idle
    Then the search response time should be less than 3 seconds
    And I should see "Search Results" heading

  @performance @api
  Scenario: TC-026 - Concurrent API requests performance
    When I make 5 concurrent API requests to /api/posts
    Then all requests should complete within 3 seconds
