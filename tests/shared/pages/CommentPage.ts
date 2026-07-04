// CommentPage - Page Object for comment functionality
class CommentPage {
  // Selectors / Locators
  get nameInput() {
    return cy.get('input[placeholder*="name" i]').last();
  }

  get commentTextarea() {
    return cy.get('textarea[placeholder*="comment" i]').last();
  }

  get submitButton() {
    return cy.contains('button', 'Add Comment');
  }

  // Actions
  addComment(name: string, comment: string): void {
    this.nameInput.clear().type(name);
    this.commentTextarea.clear().type(comment);
    this.submitButton.click();
  }
}

export { CommentPage };
export default new CommentPage();
