# Instructions for agents

This repository contains one [Agent Skill](https://agentskills.io/specification), `perfect`, and its benchmark. Read [CONTRIBUTING.md](CONTRIBUTING.md) first: it applies to you too.

## Layout

- `skills/perfect/SKILL.md`: the skill. `.claude/skills/perfect` is a symlink to its folder; do not replace it with a copy.
- `benchmark/cases/`: the inputs, wordy on purpose. Do not clean them up.
- `benchmark/results/`: written by `benchmark/run.py`. Never edit it by hand.

## Rules

- Make the smallest change that solves the problem. Do not add features, files or dependencies that nobody asked for.
- Keep the skill a single `SKILL.md`, with no scripts and only standard frontmatter fields, so that it works with any agent.
- Never weaken the skill's "Never cut" section, or a benchmark check, to get a better score.
- Write repository content in English. `benchmark/cases/meeting-fr.md` and its results are in French on purpose.
- If benchmark results change, update the table and figures in `README.md` to match.

## Before you finish

Run:

```bash
skills-ref validate skills/perfect
python3 benchmark/run.py --verify
```

Do not run the benchmark without `--verify` unless the user agrees: it calls Claude 54 times on their account.

Report what you ran and what failed. Commit or push only when asked.
