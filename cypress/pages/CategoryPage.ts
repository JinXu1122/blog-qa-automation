// CategoryPage - Page Object for category filtering
class CategoryPage {
  // Selectors / Locators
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

  get clearFilterButton() {
    return cy.contains('Clear Filter');
  }

  get posts() {
    return cy.get('article');
  }

  // Actions
  visit(): void {
    cy.visit('/');
  }

  visitCategory(category: string): void {
    cy.visit(`/?category=${category.toLowerCase()}`);
  }

  clickCategory(category: string): void {
    cy.contains(category).click();
  }

  clickClearFilter(): void {
    this.clearFilterButton.click();
  }
}

export { CategoryPage };
export default new CategoryPage();
