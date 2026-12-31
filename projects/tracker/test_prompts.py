# Ahmed Salama | Python Fundamentals & Applied Projects
from contextlib import redirect_stdout
from io import StringIO
from prompts import ask, counter
import unittest


def answers(*items):
    remaining = iter(items)
    return lambda prompt: next(remaining)


class PromptTests(unittest.TestCase):
    def test_retry_until_valid(self):
        with redirect_stdout(StringIO()) as shown:
            self.assertEqual(ask("N: ", int, read=answers("x", "7")), 7)
        self.assertIn("Try again", shown.getvalue())

    def test_attempt_limit(self):
        with redirect_stdout(StringIO()), self.assertRaises(ValueError):
            ask("N: ", int, attempts=2, read=answers("x", "y", "3"))

    def test_cancel(self):
        with self.assertRaisesRegex(ValueError, "Cancelled"):
            ask("N: ", int, read=answers("cancel"))

    def test_counters_are_independent(self):
        first, second = counter(), counter()
        first()
        self.assertEqual((first(), second()), (2, 1))
