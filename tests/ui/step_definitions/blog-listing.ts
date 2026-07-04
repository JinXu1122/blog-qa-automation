// Blog Listing and Navigation - Step Definitions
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

When('I click on the post {string}', (title: string) => {
  HomePage.clickPostByTitle(title);
});

Then('I should see the post detail page', () => {
  cy.url().should('match', /\/posts\/\d+/);
});

Then('I should see the post title {string}', (title: string) => {
  PostDetailPage.postTitle.should('have.text', title);
});

Then('I should see the post summary {string}', (summary: string) => {
  PostDetailPage.postSummary.should('contain.text', summary);
});

Then('I should see the post content {string}', (content: string) => {
  PostDetailPage.postContent.should('have.text', content);
});

Then('I should see category navigation with options {string}', (categories: string) => {
  const categoryList = categories.split(',').map((c: string) => c.trim());
  categoryList.forEach((category: string) => {
    cy.contains(category).should('be.visible');
  });
});

Given('the post {string} has {int} reads', () => {
  // View count is managed by the app
});

When('I wait for {int} seconds', (seconds: number) => {
  cy.wait(seconds * 1000);
});

Then('the view count should be {int}', (expectedCount: number) => {
  PostDetailPage.getViewCount().then((count: string) => {
    expect(parseInt(count)).to.eq(expectedCount);
  });
});

When('I return to the home page', () => {
  HomePage.visit();
});

Then('the post {string} should show {int} read', (title: string, expectedReads: number) => {
  HomePage.getViewCount(title).then((count: string) => {
    expect(parseInt(count)).to.eq(expectedReads);
  });
});
