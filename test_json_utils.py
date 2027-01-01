import unittest

from json_utils import parse_json


class ParseJsonTests(unittest.TestCase):
    def test_handles_braces_inside_a_string(self):
        self.assertEqual(
            parse_json('Result: {"explanation": "Use {the active rule}", "conflict": false}'),
            {"explanation": "Use {the active rule}", "conflict": False},
        )

    def test_skips_invalid_object_before_valid_object(self):
        self.assertEqual(
            parse_json('debug {not JSON} answer {"conflict": true}'),
            {"conflict": True},
        )

    def test_rejects_non_object_json(self):
        self.assertIsNone(parse_json('prefix [1, 2, 3] suffix'))
