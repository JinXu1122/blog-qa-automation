// Categories API - Step Definitions
import { When, Then } from 'cypress-cucumber-preprocessor/steps';

When('I send a GET request to {string}', (endpoint: string) => {
  cy.request('GET', endpoint).then((response) => {
    cy.wrap(response).as('lastResponse');
  });
});

Then('the response status should be {int}', (status: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.status).to.eq(status);
  });
});

Then('the response body should have at least {int} item', (count: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body).to.be.an('array');
    expect(response.body.length).to.be.at.least(count);
  });
});

Then('each category should have {string} and {string} and {string} fields', (field1: string, field2: string, field3: string) => {
  cy.get('@lastResponse').should((response: any) => {
    response.body.forEach((category: any) => {
      expect(category).to.have.property(field1);
      expect(category).to.have.property(field2);
      expect(category).to.have.property(field3);
    });
  });
});
