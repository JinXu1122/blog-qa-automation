@smoke
Feature: Post Deletion

  Background:
    Given there is a test post with title "Post to Delete"
    And there is a test post with title "Post to Cancel Delete"
    And I am on the home page

  @delete
  Scenario: TC-017 - Delete post
    When I delete the post "Post to Delete"
    And I accept the confirmation dialog
    Then I should not see "Post to Delete" in the post list

  @delete
  Scenario: TC-017b - Cancel delete preserves post
    When I attempt to delete the post "Post to Cancel Delete"
    And I dismiss the confirmation dialog
    Then I should still see "Post to Cancel Delete" in the post list

  @edge-case
  Scenario: TC-018 - Access invalid/non-existent post
    When I navigate to post with ID 99999
    Then I should see a 404 or "Post not found" message
