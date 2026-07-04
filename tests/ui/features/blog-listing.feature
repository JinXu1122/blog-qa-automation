@smoke
Feature: Blog Listing and Navigation

  Background:
    Given there is a test post with title "Detail View Test"
    And I am on the home page

  @view-post
  Scenario: TC-005 - View post detail with all content
    When I click on the post "Detail View Test"
    Then I should see the post detail page
    And I should see the post title "Detail View Test"
    And I should see the post summary "Detail summary"
    And I should see the post content "Detail content"

  @navigation
  Scenario: TC-006 - Category navigation is visible
    Then I should see category navigation with options "All", "Tech", "Life", "Thoughts"

  @view-count
  Scenario: TC-007 - Viewing post increases view count
    Given the post "Detail View Test" has 0 reads
    When I click on the post "Detail View Test"
    And I wait for 3 seconds
    Then the view count should be 1
    When I return to the home page
    Then the post "Detail View Test" should show 1 read

  @view-count
  Scenario: TC-008 - Repeated viewing increases count each time
    Given the post "Detail View Test" has 1 read
    When I click on the post "Detail View Test"
    And I wait for 3 seconds
    Then the view count should be 2
    When I return to the home page
    Then the post "Detail View Test" should show 2 reads
