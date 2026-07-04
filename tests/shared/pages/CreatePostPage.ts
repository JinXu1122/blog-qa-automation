// CreatePostPage - Page Object for creating new blog posts
class CreatePostPage {
  // Selectors / Locators
  get titleInput() {
    return cy.get('input[name="title"]');
  }

  get summaryInput() {
    return cy.get('input[name="summary"]');
  }

  get contentInput() {
    return cy.get('textarea[name="content"]');
  }

  get categorySelect() {
    return cy.get('select[name="categoryId"], select');
  }

  get submitButton() {
    return cy.contains('button', 'Publish Post');
  }

  // Actions
  visit(): void {
    cy.visit('/create');
  }

  fillTitle(title: string): void {
    this.titleInput.clear().type(title);
  }

  fillSummary(summary: string): void {
    this.summaryInput.clear().type(summary);
  }

  fillContent(content: string): void {
    this.contentInput.clear().type(content);
  }

  selectCategory(category: string): void {
    const categoryMap: Record<string, string> = { 'Tech': '1', 'Life': '2', 'Thoughts': '3' };
    this.categorySelect.select(categoryMap[category]);
  }

  submit(): void {
    this.submitButton.click();
  }

  createPost(title: string, summary: string, content: string, category?: string): void {
    this.fillTitle(title);
    this.fillSummary(summary);
    this.fillContent(content);
    if (category) {
      this.selectCategory(category);
    }
    this.submit();
  }
}

export { CreatePostPage };
export default new CreatePostPage();
