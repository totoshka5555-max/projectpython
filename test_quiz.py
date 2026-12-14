"""Tests for the quiz logic and terminal interaction."""

import csv
import io
import itertools
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from quiz import (
    DRINKS,
    DRINK_INFO,
    QUESTIONS,
    ask_yes_no,
    choose_drink,
    get_user_name,
    init_scores,
    read_choice,
    save_result_to_file,
    score_answers,
)


class ScoringTests(unittest.TestCase):
    def test_initial_scores_are_independent(self):
        first = init_scores()
        first[DRINKS[0]] = 10
        self.assertEqual(init_scores(), dict.fromkeys(DRINKS, 0))

    def test_all_first_answers_match_espresso(self):
        scores = score_answers([1, 1, 1, 1, 1])
        self.assertEqual(scores["Эспрессо"], 11)
        self.assertEqual(scores["Айс-латте"], 1)
        self.assertEqual(scores["Капучино"], 1)
        self.assertEqual(choose_drink(scores)[0], "Эспрессо")

    def test_all_possible_answer_combinations(self):
        options = [range(1, len(q["answers"]) + 1) for q in QUESTIONS]
        for choices in itertools.product(*options):
            scores = score_answers(choices)
            expected = dict.fromkeys(DRINKS, 0)
            for question, choice in zip(QUESTIONS, choices):
                for drink, points in question["answers"][choice - 1]["scores"].items():
                    expected[drink] += points
            winner, maximum, tied = choose_drink(scores)
            self.assertEqual(scores, expected)
            self.assertEqual(maximum, max(expected.values()))
            self.assertEqual(tied, sorted(d for d in DRINKS if expected[d] == maximum))
            self.assertEqual(winner, tied[0])

    def test_tie_is_deterministic(self):
        scores = init_scores()
        scores["Латте"] = scores["Раф"] = 5
        self.assertEqual(choose_drink(scores), ("Латте", 5, ["Латте", "Раф"]))

    def test_rejects_missing_or_invalid_answers(self):
        for choices in ([1], [1, 1, 1, 1, 0], [1, 1, 1, 1, 5]):
            with self.subTest(choices=choices), self.assertRaises(ValueError):
                score_answers(choices)

    def test_every_profile_has_description_and_traits(self):
        self.assertEqual(set(DRINK_INFO), set(DRINKS))
        for info in DRINK_INFO.values():
            self.assertTrue(info["описание"])
            self.assertTrue(info["черты"])


class InputAndExportTests(unittest.TestCase):
    def test_invalid_menu_inputs_then_valid_choice(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["", "oops", "²", "0", "9", " 2 "]), redirect_stdout(output):
            self.assertEqual(read_choice(4), 2)
        self.assertEqual(output.getvalue().count("Такого варианта нет."), 5)

    def test_yes_no_retries_and_accepts_both_languages(self):
        with patch("builtins.input", side_effect=["maybe", " YES "]), redirect_stdout(io.StringIO()):
            self.assertTrue(ask_yes_no("Повторить?"))
        with patch("builtins.input", return_value=" НЕТ "):
            self.assertFalse(ask_yes_no("Повторить?"))

    def test_blank_name_falls_back_to_guest(self):
        with patch("builtins.input", return_value="  "):
            self.assertEqual(get_user_name(), "Гость")

    def test_utf8_export_appends_without_duplicate_header(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.txt"
            scores = score_answers([1] * 5)
            save_result_to_file(path, "Тест;Имя", "Эспрессо", scores)
            save_result_to_file(path, "Гость", "Эспрессо", scores)
            with path.open(encoding="utf-8", newline="") as file:
                rows = list(csv.reader(file, delimiter=";"))
            self.assertEqual(rows[0], ["Имя", "Напиток", *DRINKS])
            self.assertEqual(rows[1], ["Тест;Имя", "Эспрессо", *[str(scores[d]) for d in DRINKS]])
            self.assertEqual(len(rows), 3)


class CLITests(unittest.TestCase):
    def test_quiz_runs_with_save_and_replay(self):
        script = Path(__file__).with_name("quiz.py")
        with tempfile.TemporaryDirectory() as folder:
            # First run saves, second run does not; the scores reset between runs.
            answers = ["Демо", "1", "1", "1", "1", "1", "да", "да",
                       "3", "3", "2", "2", "3", "нет", "нет"]
            result = subprocess.run(
                [sys.executable, str(script)],
                input="\n".join(answers) + "\n",
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=folder,
                timeout=10,
                check=True,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
            self.assertIn("Ты — напиток: Эспрессо", result.stdout)
            self.assertIn("Ты — напиток: Латте", result.stdout)
            self.assertEqual(result.stdout.count("Результат для Демо:"), 2)
            self.assertTrue((Path(folder) / "results.txt").exists())

    def test_legacy_entry_point_still_works(self):
        script = Path(__file__).with_name("code")
        result = subprocess.run(
            [sys.executable, str(script)],
            input="Демо\n1\n1\n1\n1\n1\nнет\nнет\n",
            capture_output=True, text=True, encoding="utf-8", timeout=10, check=True,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        self.assertIn("Ты — напиток: Эспрессо", result.stdout)


if __name__ == "__main__":
    unittest.main()
