// Posts API - Step Definitions
import { When, Then } from 'cypress-cucumber-preprocessor/steps';

// Store response data for chaining
let lastResponse: any = null;
let lastPostId: number = 1;

When('I send a GET request to {string}', (endpoint: string) => {
  cy.request('GET', endpoint).then((response) => {
    lastResponse = response;
    cy.wrap(response).as('lastResponse');
  });
});

When('I send a POST request to {string} with body:', (endpoint: string, dataTable: any) => {
  const body: Record<string, any> = {};
  const rows = dataTable.rows;

  for (let i = 0; i < rows.length; i++) {
    const key = rows[i].field;
    let value = rows[i].value;

    // Handle special value placeholders
    if (value === 'null') {
      value = null;
    } else if (value.startsWith('{') && value.endsWith('}')) {
      // This is a reference to previous response - handled below
    }

    // Check if value references a stored value like {postId}
    if (value === '{postId}') {
      body[key] = lastPostId;
    } else {
      body[key] = value;
    }
  }

  cy.request('POST', endpoint, body).then((response) => {
    lastResponse = response;
    cy.wrap(response).as('lastResponse');

    // Store IDs for chaining
    if (response.body && response.body.id) {
      lastPostId = response.body.id;
    }
  });
});

When('I send a DELETE request to {string}', (endpoint: string) => {
  // Handle endpoint with response reference like /api/posts/{response.id}
  let finalEndpoint = endpoint;
  if (endpoint.includes('{response.id}')) {
    finalEndpoint = endpoint.replace('{response.id}', String(lastPostId));
  }

  cy.request('DELETE', finalEndpoint).then((response) => {
    lastResponse = response;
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
      body[key] = lastPostId; // Use lastPostId as comment id placeholder
    } else {
      body[key] = value;
    }
  }

  cy.request('DELETE', endpoint, body).then((response) => {
    lastResponse = response;
    cy.wrap(response).as('lastResponse');
  });
});

When('I wait for {int} second', (seconds: number) => {
  cy.wait(seconds * 1000);
});

Then('the response status should be {int}', (status: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.status).to.eq(status);
  });
});

Then('the response body should be an empty array', () => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body).to.be.an('array');
    expect(response.body).to.have.length(0);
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
      } else if (value === '0') {
        expect(response.body[key]).to.eq(0);
      } else if (!isNaN(Number(value))) {
        expect(response.body[key]).to.eq(Number(value));
      } else {
        expect(response.body[key]).to.eq(value);
      }
    }
  });
});

Then('the response body should have {int} items', (count: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body).to.have.length(count);
  });
});

Then('the first item should have {string} containing {string}', (field: string, value: string) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body[0]).to.exist;
    expect(response.body[0][field]).to.include(value);
  });
});

Then('the first item should have {string} equal to {string}', (field: string, value: string) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body[0]).to.exist;
    expect(response.body[0][field]).to.eq(value);
  });
});

Then('the second item should have {string} equal to {string}', (field: string, value: string) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.body[1]).to.exist;
    expect(response.body[1][field]).to.eq(value);
  });
});
