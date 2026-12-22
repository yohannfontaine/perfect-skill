/**
 * Comment rendering module.
 *
 * Provides an extensible, themeable and pluggable comment rendering engine.
 */

const DEFAULT_OPTIONS = {
  theme: "light",
  tag: "article",
  showAvatar: false,
  avatarSize: 32,
  dateFormat: "short",
  debug: false,
  plugins: [],
};

const THEMES = {
  light: { className: "comment comment--light" },
  dark: { className: "comment comment--dark" },
  contrast: { className: "comment comment--contrast" },
};

/** Logger used by the renderer. */
class Logger {
  constructor(enabled) {
    this.enabled = enabled;
  }

  log(message) {
    if (this.enabled) {
      console.log(`[CommentRenderer] ${message}`);
    }
  }
}

/** Escapes HTML special characters. */
function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/** Base class for all renderers. */
class BaseRenderer {
  constructor(options = {}) {
    // Merge the options with the defaults
    this.options = { ...DEFAULT_OPTIONS, ...options };
    // Create the logger
    this.logger = new Logger(this.options.debug);
  }

  render() {
    throw new Error("render() must be implemented by subclasses");
  }
}

/** Renders comments. */
class CommentRenderer extends BaseRenderer {
  getTheme() {
    // Return the theme, or the light theme if it does not exist
    return THEMES[this.options.theme] || THEMES.light;
  }

  renderAvatar(author) {
    // Do not render the avatar if it is disabled
    if (!this.options.showAvatar) {
      return "";
    }
    const size = this.options.avatarSize;
    const initial = escapeHtml(String(author).charAt(0).toUpperCase());
    return `<span class="avatar" style="width:${size}px;height:${size}px">${initial}</span>`;
  }

  applyPlugins(html) {
    // Apply each plugin in order
    return this.options.plugins.reduce((result, plugin) => plugin(result), html);
  }

  render(author, text) {
    this.logger.log("Rendering started");
    // Get the theme
    const theme = this.getTheme();
    // Get the tag
    const tag = this.options.tag;
    // Build the HTML
    const html =
      `<${tag} class="${theme.className}">` +
      this.renderAvatar(author) +
      `<strong>${escapeHtml(author)}</strong>` +
      `<p>${escapeHtml(text)}</p>` +
      `</${tag}>`;
    // Apply the plugins
    const result = this.applyPlugins(html);
    this.logger.log("Rendering finished");
    // Return the result
    return result;
  }
}

/** Creates a renderer. */
export function createRenderer(options) {
  return new CommentRenderer(options);
}

/** Renders a comment written by a visitor. */
export function renderComment(author, text, options = {}) {
  // Create the renderer
  const renderer = createRenderer(options);
  // Render the comment
  return renderer.render(author, text);
}

export default renderComment;
