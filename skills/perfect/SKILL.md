---
name: perfect
license: MIT
description: Removes everything from code or text that is not essential to the problem it solves, pass after pass, until nothing is left to take away. Use only when the user asks for it, with /perfect or in words such as "cut this to the essential", "strip this down", "too verbose", "over-engineered".
---

# Perfect

> Perfection is achieved, not when there is nothing more to add, but when there is nothing left to take away. (Saint-Exupéry)

The target is what the user names: a file, a diff or a text. With no target, take the last content generated in the conversation. In a diff, cut only what the diff added.

## 1. State the problem

Write in one sentence the problem the content must solve, from the user's request, the conversation or the content itself. Ask only if you cannot find it. This sentence decides every cut.

## 2. Prepare

- Measure the size with `wc -m`.
- If a file has content that is not committed in git, copy it to a temporary directory first.
- For code, find the callers and the tests, and run the tests.

## 3. Cut

For each element, ask: **without it, is the problem still solved?** If yes, remove it. Start with the largest elements, since cutting one often takes the smaller ones with it.

- **Code:** unrequested features and options, abstractions with a single use, handling of cases that cannot happen, dead code, comments that repeat the code.
- **Text:** sections that do not serve the problem, repetitions, introductions and conclusions that announce or recap, obvious remarks, filler words.

Working is not a reason to stay: remove what works but was not asked for, unless something else uses it.

Then start again from the top, because each cut can make another element useless. Stop when a full pass removes nothing.

## Never cut

- Security, input validation at trust boundaries, protection against data loss, accessibility.
- Facts, figures, conditions and warnings that would change what the reader does or concludes.
- Readability. Keep clear names, full sentences and normal formatting: remove elements, do not compress them.

Add nothing, and do not fix bugs: report them.

## 4. Verify

Run the tests again, or exercise the requested behavior if there are none. For text, check that each essential point of the original is still there. Restore any cut that broke something.

## 5. Report

Edit a file in place; give a text from the conversation in the reply. Then, in the user's language, report only:

- the size before and after, in characters
- one line naming the substance removed (features, sections, facts), so the user can ask for it back
- where the copy is, if you made one

If nothing could be removed, say so.
