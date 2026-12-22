# Results

Characters, median of 3 run(s). Models: claude-opus-5-6.

| Case | Before | `simplify` | `essential` | `perfect` |
|---|--:|--:|--:|--:|
| `config.py` | 2385 | 518 (−78%) | 418 (−82%) | 376 (−84%) |
| `comment.mjs` | 2902 | 474 (−84%) | 407 (−86%) | 339 (−88%) |
| `cli-doc.md` | 2252 | 575 (−74%) | 459 (−80%) | 492 (−78%) |
| `email.txt` | 1601 | 522 (−67%) | 404 (−75%) | 415 (−74%) |
| `meeting-fr.md` | 1643 | 651 (−60%) | 555 (−66%) | 551 (−66%) |
| `architecture.svg` | 4649 | 1203 (−74%) | 1129 (−76%) | 1043 (−78%) |
| **Mean cut** | | **−73%** | **−77%** | **−78%** |
| Essentials kept | | 18/18 | 18/18 | 18/18 |
| Original recoverable | | 0/18 | 0/18 | 18/18 |
| Mean cost per run | | $0.13 | $0.13 | $0.20 |
