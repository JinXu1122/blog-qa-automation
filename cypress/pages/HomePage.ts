// HomePage - Page Object for the blog home page
class HomePage {
  // Selectors / Locators
  get writePostButton() {
    return cy.contains('Write Post').first();
  }

  get mainWritePostButton() {
    return cy.contains('Write Post').eq(1);
  }

  get postCards() {
    return cy.get('a[href^="/posts/"]');
  }

  get categoryAll() {
    return cy.contains('All');
  }

  get categoryTech() {
    return cy.contains('Tech');
  }

  get categoryLife() {
    return cy.contains('Life');
  }

  get categoryThoughts() {
    return cy.contains('Thoughts');
  }

  get searchInput() {
    return cy.get('input[placeholder*="Search" i]');
  }

  get searchButton() {
    return cy.contains('button', 'Search');
  }

  get clearFilterButton() {
    return cy.contains('Clear Filter');
  }

  get emptyState() {
    return cy.contains('No posts yet');
  }

  // Actions
  visit(): void {
    cy.visit('/');
  }

  clickHeaderWritePost(): void {
    this.writePostButton.click();
  }

  clickMainWritePost(): void {
    this.mainWritePostButton.click();
  }

  clickCategory(category: string): void {
    cy.contains(category).click();
  }

  clickFirstPost(): void {
    this.postCards.first().click();
  }

  clickPostByTitle(title: string): void {
    cy.get(`article:has-text("${title}") a[href^="/posts/"]`).click();
  }

  search(query: string): void {
    this.searchInput.clear().type(query);
    this.searchButton.click();
  }

  clickClearFilter(): void {
    this.clearFilterButton.click();
  }

  deletePost(title: string): void {
    cy.on('window:confirm', () => true);
    cy.get(`article:has-text("${title}") button:has-text("Delete")`).click();
  }

  getPostCount() {
    return cy.get('article').its('length');
  }

  getViewCount(title: string): Cypress.Chainable<string> {
    return cy.get(`article:has-text("${title}")`).invoke('text').then((text: string) => {
      const match = text.match(/(\d+)\s*Read/);
      return match ? match[1] : '0';
    });
  }
}

export { HomePage };
export default new HomePage();
