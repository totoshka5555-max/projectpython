# Which Coffee Drink Are You?

A small interactive command-line quiz written in Python. Users answer five questions and receive a coffee-drink personality match based on a weighted scoring system.

## Features

- Five coffee profiles: espresso, cappuccino, latte, raf and iced latte.
- Multiple-choice questions with weighted answers.
- Input validation for menu choices and yes/no prompts.
- Score aggregation and result selection, including tie handling.
- A short description and personality traits for the selected drink.
- Optional export of results to `results.txt`.
- Option to replay the quiz without restarting the program.

## Tech stack

- Python 3
- Standard library only — no third-party packages required.

## Run locally

1. Install Python 3.
2. Clone the repository:
   ```bash
   git clone https://github.com/totoshka5555-max/projectpython.git
   ```
3. Open the project folder and run:
   ```bash
   python code
   ```
4. Follow the prompts in the terminal.

## How the scoring works

Each answer adds points to one or more drink profiles. After the final question, the program finds the highest score and displays the matching drink. If multiple drinks share the highest score, the current implementation selects the first one after sorting the tied names alphabetically.

## Concepts demonstrated

- Lists and nested dictionaries
- Functions and modular program structure
- `for` and `while` loops
- Conditional logic and input validation
- String methods and sets
- File writing with UTF-8 encoding
- Basic scoring and result aggregation

## Project status

An educational Python console project. It does not use a web interface, external APIs or third-party dependencies.

---

**Project type:** Python fundamentals / CLI application  
**Repository:** [totoshka5555-max/projectpython](https://github.com/totoshka5555-max/projectpython)
