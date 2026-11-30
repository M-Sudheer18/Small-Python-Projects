# Small Python Projects

A collection of small console programs I built when I started learning Python. Each folder is a standalone project that practises a different set of concepts.

## Projects

| Project | Folder | What it is | Main concepts |
|---|---|---|---|
| Escape Room | `Escape/` | Solve door challenges before you run out of lives | Functions, loops, sets, `random`, `*args` |
| Word Wizard | `Game_Wizard/` | Analyses a sentence and "casts spells" with its words | Strings, decorators, generators, lambdas |
| Gladiator Battle | `Gladiator/` | Turn-based fight with breakable weapons | Classes, inheritance, custom exceptions |
| Spy Log Analyzer | `Agent/` | Multiple "agents" scan log files and build a report | Threading, regex, file handling, `pickle`, `zipfile` |

## Requirements

- Python 3.6 or newer
- No external packages (standard library only)

## Getting Started

```bash
git clone https://github.com/M-Sudheer18/Small-Python-Projects.git
cd Small-Python-Projects
```

On some systems, use `python3` instead of `python`.

---

## 1. Escape Room

```bash
python Escape/game.py
```

You start with 3 lives. Choose from the menu:

| Choice | Door | Challenge | Attempts |
|---|---|---|---|
| 1 | Math Door | Solve an arithmetic question | 1 |
| 2 | Pattern Door | Guess the secret word | 2 |
| 3 | Puzzle Door | Guess a number from 1 to 5 | 2 |
| 4 | Exit | Leave the game | - |

Failing a door costs one life. Solving it earns a random badge. The game ends when you choose 4 or lose all your lives.

**Concepts:** functions with default arguments, variable-length arguments, `while` and `for` loops, conditionals, sets.

## 2. Word Wizard

```bash
python Game_Wizard/magic.py
```

Enter any sentence and the program shows:

- Its length, reversed form, uppercase and lowercase versions
- The list of words, and whether it contains "magic"
- Words longer than 4 characters, and capitalized words
- The length of each word and the set of unique words
- Word statistics
- A "spell" for each long word

**Concepts:** string methods and slicing, decorators, generators, `lambda` with `map` and `filter`, list comprehensions, sets, dictionaries.

## 3. Gladiator Battle

```bash
python Gladiator/game.py
```

Hercules (spear, 15 damage) fights the Beast (claws, 10 damage). Both start with 100 HP. Press Enter to play each round.

Each weapon survives 2 attacks. After the spear breaks, Hercules punches for 5 damage. After the claws break, the Beast can no longer attack.

**Concepts:** classes and objects, nested classes, class variables, inheritance, `super()`, method overriding, custom exceptions.

## 4. Spy Log Analyzer

Run this one from inside its folder, because it uses relative paths:

```bash
cd Agent
python spy_log.py
```

The program:

1. Starts one thread for each file in `secret_files/`, with at most 3 working at once
2. Extracts emails, dates, operation codes and keywords (`TOP-SECRET`, `URGENT`, `CONFIDENTIAL`)
3. Writes a report for each file to `extracted_report/`
4. Saves all results to `intel.pkl`
5. Packs the results into `mission_report.zip`

Operation codes are matched in the form `AB-12-XYZ` (two letters, two digits, then letters).

**Concepts:** threads, `Lock`, `Semaphore`, regular expressions, file reading and writing, `seek()`, serialization, ZIP archives.

---

## Project Structure

```
Small-Python-Projects/
├── Agent/
│   ├── secret_files/       # Input log files
│   ├── extracted_report/   # Generated reports
│   └── spy_log.py
├── Escape/
│   └── game.py
├── Game_Wizard/
│   └── magic.py
└── Gladiator/
    └── game.py
```

## Future Improvements

- Handle non-number input in the Escape Room instead of crashing
- Add the missing "4." label to the Exit option in the Escape Room menu
- End the Gladiator battle when the Beast runs away
- Put each report field on its own line in the Spy Log Analyzer
- Add a `.gitignore` for `__pycache__/` and generated files

## Author

**M Sudheer** ([@M-Sudheer18](https://github.com/M-Sudheer18))
