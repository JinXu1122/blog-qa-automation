@smoke
Feature: Blog Navigation and Post Creation

  Background:
    Given the blog is clean with no posts
    And I am on the home page

  @create-post
  Scenario: TC-001 - Empty blog shows no posts state
    Then I should see "No posts yet" message

  @navigation
  Scenario: TC-002a - Navigate to create post via header Write Post button
    When I click the header Write Post button
    Then I should be on the create post page

  @navigation
  Scenario: TC-002b - Navigate to create post via main Write Post button
    When I click the main Write Post button
    Then I should be on the create post page

  @create-post
  Scenario: TC-003 - Create post with valid inputs
    When I navigate to create post page
    And I fill in title "Test Post"
    And I fill in summary "Test summary"
    And I fill in content "Test content"
    And I submit the post
    Then I should be on the home page
    And I should see "Test Post" in the post list

  @create-post @category
  Scenario: TC-004 - Create post with category
    When I navigate to create post page
    And I fill in title "Tech Post"
    And I fill in summary "Tech summary"
    And I fill in content "Tech content"
    And I select category "Tech"
    And I submit the post
    Then I should be on the home page
    And I should see "Tech Post" in the post list
    And I should see "Tech" category tag on the post
