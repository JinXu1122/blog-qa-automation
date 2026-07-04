// Comments API - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';

let lastPostId: number = 1;
let lastCommentId: number = 1;

Given('I send a POST request to {string} with body:', (endpoint: string, dataTable: any) => {
  const body: Record<string, any> = {};
  const rows = dataTable.rows;

  for (let i = 0; i < rows.length; i++) {
    const key = rows[i].field;
    let value = rows[i].value;

    // Handle special values
    if (value === 'null') {
      body[key] = null;
    } else if (value === '{postId}') {
      body[key] = lastPostId;
    } else if (value === '{commentId}') {
      body[key] = lastCommentId;
    } else {
      body[key] = value;
    }
  }

  cy.request('POST', endpoint, body).then((response) => {
    if (response.body && response.body.id) {
      if (response.body.authorName !== undefined) {
        // This is likely a comment response
        lastCommentId = response.body.id;
      } else {
        // This is a post response
        lastPostId = response.body.id;
      }
    }
    cy.wrap(response).as('lastResponse');
  });
});

When('I send a POST request to {string} with body:', (endpoint: string, dataTable: any) => {
  const body: Record<string, any> = {};
  const rows = dataTable.rows;

  for (let i = 0; i < rows.length; i++) {
    const key = rows[i].field;
    let value = rows[i].value;

    if (value === 'null') {
      body[key] = null;
    } else if (value === '{postId}') {
      body[key] = lastPostId;
    } else if (value === '{commentId}') {
      body[key] = lastCommentId;
    } else {
      body[key] = value;
    }
  }

  cy.request('POST', endpoint, body).then((response) => {
    if (response.body && response.body.id) {
      if (response.body.authorName !== undefined) {
        lastCommentId = response.body.id;
      } else {
        lastPostId = response.body.id;
      }
    }
    cy.wrap(response).as('lastResponse');
  });
});

When('I send a DELETE request to {string} with body:', (endpoint: string, dataTable: any) => {
  const body: Record<string, any> = {};
  const rows = dataTable.rows;

  for (let i = 0; i < rows.length; i++) {
    const key = rows[i].field;
    let value = rows[i].value;

    if (value === '{commentId}') {
      body[key] = lastCommentId;
    } else if (value === '{postId}') {
      body[key] = lastPostId;
    } else {
      body[key] = value;
    }
  }

  cy.request('DELETE', endpoint, body).then((response) => {
    cy.wrap(response).as('lastResponse');
  });
});

Then('the response status should be {int}', (status: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.status).to.eq(status);
  });
});

Then('the response should contain:', (dataTable: any) => {
  cy.get('@lastResponse').should((response: any) => {
    const rows = dataTable.rows;
    for (let i = 0; i < rows.length; i++) {
      const key = rows[i].field;
      let value = rows[i].value;

      if (value === 'null') {
        expect(response.body[key]).to.be.null;
      } else if (value === '{postId}') {
        expect(response.body[key]).to.eq(lastPostId);
      } else if (!isNaN(Number(value))) {
        expect(response.body[key]).to.eq(Number(value));
      } else {
        expect(response.body[key]).to.eq(value);
      }
    }
  });
});
