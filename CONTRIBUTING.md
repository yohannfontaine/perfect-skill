# Contributing

The best contribution removes something.

1. For anything other than a small fix, open an issue first.
2. Change `skills/perfect/SKILL.md`. Every line you add must improve a result that you can show.
3. Check the format and the published results:

   ```bash
   skills-ref validate skills/perfect
   python3 benchmark/run.py --verify
   ```

   `skills-ref` comes from [agentskills/agentskills](https://github.com/agentskills/agentskills/tree/main/skills-ref). `--verify` needs Python 3.10+ and Node.js, and does not call Claude.

4. If you changed the skill's behavior, run the benchmark again and commit `benchmark/results`. It calls Claude 54 times on your account:

   ```bash
   python3 benchmark/run.py --runs 3
   ```

To add a case, put the file in `benchmark/cases/` and describe it in `benchmark/cases.json`, with either the facts it must keep (`keep`) or a test (`test`). Use only content that you have the right to publish.

By contributing, you agree that your work is released under the [MIT license](LICENSE) and that you follow the [code of conduct](CODE_OF_CONDUCT.md).
