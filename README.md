# perfect

> Perfection is achieved, not when there is nothing more to add, but when there is nothing left to take away.
> — Antoine de Saint-Exupéry

AI-generated code and text are often too long and too complicated. `perfect` is an [Agent Skill](https://agentskills.io) that removes everything that is not essential to the problem, pass after pass, until nothing is left to take away.

It removes features nobody asked for, not only words. It keeps security checks, important facts and readability, keeps a copy of uncommitted originals, and tells you what it removed.

## Example

Original request: *a function `renderComment(author, text)` that returns the HTML of a comment*. The [generated file](benchmark/cases/comment.mjs) has 2,902 characters, with themes, avatars, plugins and a logger. After `/perfect`, 339 are left:

```js
function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

export function renderComment(author, text) {
  return `<article><strong>${escapeHtml(author)}</strong><p>${escapeHtml(text)}</p></article>`;
}
```

It also works on SVG images, here from 4,649 to 1,043 characters:

| Before | After |
|---|---|
| ![Diagram with gradients, shadows and slogans](benchmark/cases/architecture.svg) | ![The same diagram with three plain boxes and two arrows](benchmark/results/perfect/architecture.svg) |

## Install

```bash
npx skills add yohannfontaine/perfect-skill
```

Or copy `skills/perfect` into your agent's skills directory, such as `~/.claude/skills/` for Claude Code.

## Use

```
/perfect src/config.py. Original request: read a JSON config file
```

With no file, it works on the last content generated in the conversation. Give the original request when you can: it decides what is essential. Read the list of removed items before you commit, because a feature that you need but did not mention can be cut.

## Benchmark

Characters left, median of 3 runs with Claude Opus 5.6 in Claude Code:

| Case | Before | "Simplify" | "Simplify: remove everything that is not essential" | `/perfect` |
|---|--:|--:|--:|--:|
| [Python](benchmark/cases/config.py) | 2385 | 518 (−78%) | 418 (−82%) | [376](benchmark/results/perfect/config.py) (−84%) |
| [JavaScript](benchmark/cases/comment.mjs) | 2902 | 474 (−84%) | 407 (−86%) | [339](benchmark/results/perfect/comment.mjs) (−88%) |
| [Documentation](benchmark/cases/cli-doc.md) | 2252 | 575 (−74%) | 459 (−80%) | [492](benchmark/results/perfect/cli-doc.md) (−78%) |
| [Email](benchmark/cases/email.txt) | 1601 | 522 (−67%) | 404 (−75%) | [415](benchmark/results/perfect/email.txt) (−74%) |
| [Meeting summary, in French](benchmark/cases/meeting-fr.md) | 1643 | 651 (−60%) | 555 (−66%) | [551](benchmark/results/perfect/meeting-fr.md) (−66%) |
| [SVG diagram](benchmark/cases/architecture.svg) | 4649 | 1203 (−74%) | 1129 (−76%) | [1043](benchmark/results/perfect/architecture.svg) (−78%) |
| **Mean cut** | | **−73%** | **−77%** | **−78%** |
| Essentials kept | | 18/18 | 18/18 | 18/18 |
| Original still on disk | | 0/18 | 0/18 | **18/18** |
| Mean cost per run | | $0.13 | $0.13 | $0.20 |

**What this shows.** `/perfect` cuts more than "simplify", but about as much as a well-written prompt. What it adds is a copy of the original every time, for about 50% more cost.

**Limits.** The six inputs were written for this benchmark and are wordy on purpose, so expect smaller cuts on real content. All three prompts include the original request. "Essentials kept" means that the code passes its tests, including one attack on its security check, or that a list of required facts is still present. It does not measure writing quality.

Run it again with `python3 benchmark/run.py`. Every run is in [`runs.json`](benchmark/results/runs.json).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Released under the [MIT license](LICENSE).
