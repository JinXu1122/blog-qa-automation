// Post Deletion - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import HomePage from '../../shared/pages/HomePage';

Given('there is a test post with title {string}', (title: string) => {
  cy.request('POST', '/api/posts', {
    title,
    summary: `${title} summary`,
    content: `${title} content`,
    categoryId: null
  });
});

When('I delete the post {string}', (title: string) => {
  HomePage.deletePost(title);
});

When('I accept the confirmation dialog', () => {
  // Handled by HomePage.deletePost
});

Then('I should not see {string} in the post list', (title: string) => {
  cy.contains(title).should('not.exist');
});

When('I attempt to delete the post {string}', (title: string) => {
  cy.on('window:confirm', () => false);
  HomePage.deletePost(title);
});

When('I dismiss the confirmation dialog', () => {
  // Handled by window:confirm interceptor above
});

Then('I should still see {string} in the post list', (title: string) => {
  cy.contains(title).should('be.visible');
});

When('I navigate to post with ID {int}', (id: number) => {
  cy.visit(`/posts/${id}`);
});

Then('I should see a 404 or {string} message', (message: string) => {
  cy.get('body').then(($body: JQuery) => {
    const has404 = $body.text().includes('404');
    const hasNotFound = $body.text().includes(message);
    expect(has404 || hasNotFound).to.be.true;
  });
});
