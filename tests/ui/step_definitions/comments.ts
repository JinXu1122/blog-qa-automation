// Commenting System - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import HomePage from '../../shared/pages/HomePage';
import PostDetailPage from '../../shared/pages/PostDetailPage';

Given('there is a test post with title {string}', (title: string) => {
  cy.request('POST', '/api/posts', {
    title,
    summary: `${title} summary`,
    content: `${title} content`,
    categoryId: null
  });
});

When('I add a comment with name {string} and text {string}', (name: string, comment: string) => {
  PostDetailPage.addComment(name, comment);
});

Then('I should see the comment {string} on the post', (comment: string) => {
  cy.contains(comment).should('be.visible');
});

Then('the view count should still be {int}', (expectedCount: number) => {
  PostDetailPage.viewCount.invoke('text').then((text: string) => {
    const match = text.match(/(\d+)\s*Read/);
    expect(parseInt(match![1])).to.eq(expectedCount);
  });
});

Then('the post {string} should show {int} read', (title: string, expectedReads: number) => {
  HomePage.getViewCount(title).then((count: string) => {
    expect(parseInt(count)).to.eq(expectedReads);
  });
});
