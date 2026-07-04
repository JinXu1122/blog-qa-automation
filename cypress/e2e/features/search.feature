@smoke
Feature: Search Functionality

  Background:
    Given there is a test post with title "Next.js Guide" and summary "Next.js tutorial"
    And there is a test post with title "JavaScript Tutorial" and summary "JS learning"
    And I am on the home page

  @search
  Scenario: TC-012 - Search with matching results
    When I search for "Next.js"
    Then I should see "Next.js Guide" in the search results
    And the URL should contain search query "Next.js"

  @search
  Scenario: TC-012b - Search is case-insensitive
    When I search for "javascript" in lowercase
    Then I should see "JavaScript Tutorial" in the search results
    When I clear the search
    And I click the search button
    Then I should see all posts
    When I search for "javaScript" in mixed case
    Then I should see "JavaScript Tutorial" in the search results

  @search
  Scenario: TC-013 - Search with no matching results
    When I search for "xyz123"
    Then I should see "No posts yet" message
