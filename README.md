# ☕ Which Coffee Drink Are You?

A Russian-language Python command-line quiz inspired by a coffee shop menu. Answer five multiple-choice questions and discover which of five coffee drinks matches your preferences. Each answer awards weighted points, so the result is based on the full set of answers rather than a single choice.

**Python 3 · Standard library · CLI · Unit tests**

## Quick start

No third-party packages are needed.

```bash
git clone https://github.com/totoshka5555-max/projectpython.git
cd projectpython
python3 quiz.py
```

On Windows, use `python quiz.py` if `python3` is unavailable.

### Example result

For a player selecting the first answer to each question:

```text
Результат для Демо:
Ты — напиток: Эспрессо
...
Таблица набранных баллов:
  Эспрессо     11
  Капучино     1
  Латте        0
  Раф          0
  Айс-латте    1
```

The program also shows a drink description and personality traits. The player can save the result to `results.txt` and replay without restarting.

## How it works

1. **Collect answers:** five questions, each with four options. Invalid input is rejected and prompted again.
2. **Aggregate scores:** each option adds points to one or more drink profiles.
3. **Select the result:** the highest-scoring drink wins. If scores tie, the first name in alphabetical order wins, making the result deterministic.
4. **Show and export:** display the result and all scores; optionally append an escaped, UTF-8, semicolon-separated row to a local text file.

## Project structure

| File | Purpose |
| --- | --- |
| [`quiz.py`](quiz.py) | Quiz data, scoring, input validation, and CLI |
| [`test_quiz.py`](test_quiz.py) | Automated tests for scoring, validation, export, and the CLI |
| [`code`](code) | Compatibility launcher for the original `python code` command |
| [`.gitignore`](.gitignore) | Excludes generated results and Python cache files |

## Tests

Run the standard-library test suite:

```bash
python3 -m unittest -v
```

The tests cover all 1,024 possible answer combinations, tie handling, invalid inputs, UTF-8 result export, replay, and both command-line entry points.

## Concepts demonstrated

- Lists and nested dictionaries for structured quiz data
- Weighted scoring and deterministic result selection
- Functions, loops, conditional logic, and input validation
- Local file I/O with Python's `csv` and `pathlib` modules
- Automated unit and command-line integration tests using `unittest`

This is an educational Python fundamentals project, not a scientific personality assessment or a production service. No network connection, accounts, or APIs are required to run it.

---
Built as a small Python console project.
