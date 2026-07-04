// Blog Navigation and Creation - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import HomePage from '../../shared/pages/HomePage';
import CreatePostPage from '../../shared/pages/CreatePostPage';

Given('the blog is clean with no posts', () => {
  cy.request('POST', '/api/test/cleanup');
});

Given('I am on the home page', () => {
  HomePage.visit();
});

When('I click the header Write Post button', () => {
  HomePage.clickHeaderWritePost();
});

When('I click the main Write Post button', () => {
  HomePage.clickMainWritePost();
});

Then('I should be on the create post page', () => {
  cy.url().should('include', '/create');
});

When('I navigate to create post page', () => {
  HomePage.visit();
  HomePage.clickMainWritePost();
});

When('I fill in title {string}', (title: string) => {
  CreatePostPage.fillTitle(title);
});

When('I fill in summary {string}', (summary: string) => {
  CreatePostPage.fillSummary(summary);
});

When('I fill in content {string}', (content: string) => {
  CreatePostPage.fillContent(content);
});

When('I select category {string}', (category: string) => {
  CreatePostPage.selectCategory(category);
});

When('I submit the post', () => {
  CreatePostPage.submit();
});

Then('I should be on the home page', () => {
  cy.url().should('eq', Cypress.config().baseUrl + '/');
});

Then('I should see {string} in the post list', (title: string) => {
  cy.contains(title).should('be.visible');
});

Then('I should see {string} category tag on the post', (category: string) => {
  cy.get(`article a:text-is("${category}")`).should('be.visible');
});
