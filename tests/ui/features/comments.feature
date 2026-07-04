@smoke
Feature: Commenting System

  Background:
    Given there is a test post with title "Post for Comment"
    And I am on the home page

  @comment
  Scenario: TC-009 - Add comment successfully
    When I click on the post "Post for Comment"
    And I add a comment with name "John" and text "Great post!"
    Then I should see the comment "Great post!" on the post

  @comment
  Scenario: TC-010 - Add multiple comments
    When I click on the post "Post for Comment"
    And I add a comment with name "User2" and text "Second comment"
    Then I should see the comment "Second comment" on the post
    And I should see the comment "Great post!" on the post

  @comment @view-count
  Scenario: TC-011 - Comment does not increase view count
    Given the post "Post for Comment" has 1 read
    When I click on the post "Post for Comment"
    And I add a comment with name "Tester" and text "Nice!"
    Then the view count should still be 1
    When I return to the home page
    Then the post "Post for Comment" should show 1 read
