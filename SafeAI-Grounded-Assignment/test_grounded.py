"""Automated checks for the basic claim-labeling behavior."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from grounded import (
    PARTIALLY_SUPPORTED,
    SUPPORTED,
    UNSUPPORTED,
    check_answer,
    label_claim,
    main,
)


class GroundedTests(unittest.TestCase):
    def setUp(self):
        self.reference = "Mira owns a blue bicycle. She rides it to work."

    def test_supported_claim(self):
        self.assertEqual(
            label_claim(self.reference, "Mira owns a blue bicycle."), SUPPORTED
        )

    def test_unsupported_claim(self):
        self.assertEqual(
            label_claim(self.reference, "Jupiter has purple rings."), UNSUPPORTED
        )

    def test_partially_supported_claim(self):
        self.assertEqual(
            label_claim(self.reference, "Mira owns a red bicycle."),
            PARTIALLY_SUPPORTED,
        )

    def test_empty_answer_has_no_claims(self):
        self.assertEqual(check_answer(self.reference, ""), [])

    def test_cli_prints_claims_and_labels(self):
        output = StringIO()
        with patch("builtins.input", side_effect=[self.reference, "Mira owns a blue bicycle. Mira has rings!"]), redirect_stdout(output):
            main()

        self.assertIn("Mira owns a blue bicycle. -> Supported", output.getvalue())
        self.assertIn("Mira has rings! -> Partially supported", output.getvalue())
    def test_answer_is_split_into_claims(self):
        result = check_answer(self.reference, "Mira owns a blue bicycle. Mira has rings!")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["label"], SUPPORTED)
        self.assertEqual(result[1]["label"], PARTIALLY_SUPPORTED)


if __name__ == "__main__":
    unittest.main()




