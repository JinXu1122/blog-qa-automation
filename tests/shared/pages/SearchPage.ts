// SearchPage - Page Object for search functionality
class SearchPage {
  // Selectors / Locators
  get searchInput() {
    return cy.get('input[placeholder*="Search" i]');
  }

  get searchButton() {
    return cy.contains('button', 'Search');
  }

  get clearButton() {
    return cy.contains('text=Clear, text=Clear Filter');
  }

  get searchResultsTitle() {
    return cy.get('h1');
  }

  // Actions
  visit(): void {
    cy.visit('/');
  }

  search(query: string): void {
    this.searchInput.clear().type(query);
    this.searchButton.click();
  }

  clearSearch(): void {
    this.searchInput.clear();
  }

  clickSearch(): void {
    this.searchButton.click();
  }
}

export { SearchPage };
export default new SearchPage();
