import unittest
from dataclasses import fields
from pathlib import Path

from dotenv import dotenv_values

from food_log.limits import DEFAULT_LIMITS, Limits


class LimitsTests(unittest.TestCase):
    def test_example_and_readme_cover_all_settings(self):
        root = Path(__file__).resolve().parents[1]
        example = dotenv_values(root / ".env.example")
        readme = (root / "README.md").read_text()
        for field in fields(Limits):
            key = "FOOD_LOG_" + field.name.upper()
            self.assertEqual(example.get(key), str(getattr(DEFAULT_LIMITS, field.name)))
        for key in example:
            self.assertIn(f"`{key}`", readme)
        self.assertEqual(Limits.from_env(example), DEFAULT_LIMITS)

    def test_malformed_and_unsafe_limits_report_the_variable_name(self):
        key = "FOOD_LOG_MAX_MEAL_PHOTOS"
        for value in ("", "zero", "0", "-1", "3000000000"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, key):
                Limits.from_env({key: value})
        with self.assertRaisesRegex(ValueError, "FOOD_LOG_OWNER_PAUSE_AFTER_EVENTS_PER_MINUTE"):
            Limits.from_env({"FOOD_LOG_OWNER_PAUSE_AFTER_EVENTS_PER_MINUTE": "30"})
