"""Focused tests for GroundCheck's sentence splitting and verdict rules."""

import unittest

from checker import Verdict, split_claims, verify_answer
from examples import EXAMPLE_CASES


class SplitClaimsTests(unittest.TestCase):
    def test_splits_sentences_and_ignores_empty_whitespace(self) -> None:
        self.assertEqual(
            split_claims("  First fact. Second fact! \nThird fact? "),
            ["First fact.", "Second fact!", "Third fact?"],
        )

    def test_empty_answer_has_no_claims(self) -> None:
        self.assertEqual(split_claims(" \n "), [])


class VerifyAnswerTests(unittest.TestCase):
    def test_example_cases_have_expected_verdicts(self) -> None:
        for example in EXAMPLE_CASES:
            with self.subTest(example=example["name"]):
                results = verify_answer(example["reference"], example["answer"])
                self.assertEqual(
                    [result.verdict for result in results],
                    example["expected_verdicts"],
                )

    def test_additional_fact_is_partially_supported(self) -> None:
        results = verify_answer(
            "The plan costs $12 per month and includes 5 GB of data.",
            "The plan costs $12 per month, includes 5 GB of data, "
            "and includes unlimited calls.",
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].verdict, Verdict.PARTIALLY_SUPPORTED)
        self.assertIn("unlimited calls", results[0].rationale)

    def test_numeric_mismatch_is_unsupported(self) -> None:
        result = verify_answer(
            "The device weighs 1.2 kg.",
            "The device weighs 2.1 kg.",
        )[0]

        self.assertEqual(result.verdict, Verdict.UNSUPPORTED)

    def test_reversed_word_order_does_not_count_as_support(self) -> None:
        result = verify_answer(
            "Dogs bite people.",
            "People bite dogs.",
        )[0]

        self.assertEqual(result.verdict, Verdict.UNSUPPORTED)

    def test_comma_formatted_number_matches_plain_number(self) -> None:
        result = verify_answer(
            "The grant is $1,200.",
            "The grant is $1200.",
        )[0]

        self.assertEqual(result.verdict, Verdict.SUPPORTED)

    def test_negation_does_not_match_opposite_polarity(self) -> None:
        result = verify_answer(
            "Employees do not receive sick leave.",
            "Employees receive sick leave.",
        )[0]

        self.assertEqual(result.verdict, Verdict.UNSUPPORTED)

    def test_unmatched_answer_component_does_not_hide_supported_sentence(self) -> None:
        results = verify_answer(
            "Employees receive 20 days of annual leave.",
            "Employees receive 20 days of annual leave. "
            "Employees can work remotely.",
        )

        self.assertEqual(
            [result.verdict for result in results],
            [Verdict.SUPPORTED, Verdict.UNSUPPORTED],
        )


if __name__ == "__main__":
    unittest.main()
