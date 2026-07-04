// Search Functionality - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import SearchPage from '../../shared/pages/SearchPage';

Given('there is a test post with title {string} and summary {string}', (title: string, summary: string) => {
  cy.request('POST', '/api/posts', {
    title,
    summary,
    content: `${title} content`,
    categoryId: null
  });
});

When('I search for {string}', (query: string) => {
  SearchPage.search(query);
});

When('I search for {string} in lowercase', (query: string) => {
  SearchPage.search(query);
});

When('I search for {string} in mixed case', (query: string) => {
  SearchPage.search(query);
});

Then('I should see {string} in the search results', (title: string) => {
  cy.contains(title).should('be.visible');
});

Then('the URL should contain search query {string}', (query: string) => {
  cy.url().should('include', `q=${encodeURIComponent(query)}`);
});

When('I clear the search', () => {
  SearchPage.clearSearch();
});

When('I click the search button', () => {
  SearchPage.clickSearch();
});

Then('I should see all posts', () => {
  cy.request('GET', '/api/posts').then((response: Cypress.Response<any>) => {
    const postCount = response.body.length;
    cy.get('article').should('have.length', postCount);
  });
});

Then('I should see {string} message', (message: string) => {
  cy.contains(message).should('be.visible');
});
