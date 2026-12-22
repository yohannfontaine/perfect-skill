function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

export function renderComment(author, text) {
  return (
    `<article class="comment comment--light">` +
    `<strong>${escapeHtml(author)}</strong>` +
    `<p>${escapeHtml(text)}</p>` +
    `</article>`
  );
}
