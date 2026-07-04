@smoke
Feature: Category Filtering

  Background:
    Given there is a "Tech" post with title "Tech Category Post"
    And there is a "Life" post with title "Life Category Post"
    And I am on the home page

  @category @filter
  Scenario: TC-014 - Filter posts by category
    When I click on category "Tech"
    Then the URL should contain "category=tech"
    And I should see only "Tech" category posts

  @category @filter
  Scenario: TC-015 - Clear filter returns all posts
    Given I am viewing "Tech" category
    When I click clear filter
    Then I should be on the home page
    And I should see all posts

  @category @search
  Scenario: TC-016 - Search text cleared when switching category
    Given I have searched for "test"
    When I click on category "Tech"
    Then the search input should be empty
