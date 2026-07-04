// PostDetailPage - Page Object for viewing post details
class PostDetailPage {
  // Selectors / Locators
  get article() {
    return cy.get('article');
  }

  get postTitle() {
    return cy.get('h1');
  }

  get postSummary() {
    return cy.get('.text-xl');
  }

  get postContent() {
    return cy.get('.whitespace-pre-wrap');
  }

  get viewCount() {
    return cy.get('text=/\\d+ Read/');
  }

  get nameInput() {
    return cy.get('input[placeholder*="name" i]').last();
  }

  get commentTextarea() {
    return cy.get('textarea[placeholder*="comment" i]').last();
  }

  get addCommentButton() {
    return cy.contains('button', 'Add Comment').last();
  }

  // Actions
  visit(postId: number): void {
    cy.visit(`/posts/${postId}`);
  }

  getViewCount(): Cypress.Chainable<string> {
    return this.viewCount.invoke('text').then((text: string) => {
      const match = text.match(/(\d+)\s*Read/);
      return match ? match[1] : '0';
    });
  }

  addComment(name: string, comment: string): void {
    this.nameInput.clear().type(name);
    this.commentTextarea.clear().type(comment);
    this.addCommentButton.click();
  }
}

export { PostDetailPage };
export default new PostDetailPage();
