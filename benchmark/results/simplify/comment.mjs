function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/** Returns the HTML of a comment. Author and text are escaped. */
export function renderComment(author, text) {
  return (
    `<article class="comment comment--light">` +
    `<strong>${escapeHtml(author)}</strong>` +
    `<p>${escapeHtml(text)}</p>` +
    `</article>`
  );
}
