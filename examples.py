"""Three self-written example cases covering the supported verdicts."""

from checker import Verdict


EXAMPLE_CASES = [
    {
        "name": "Supported leave allowance",
        "reference": "Employees receive 20 days of annual leave.",
        "answer": "Employees receive 20 days of annual leave.",
        "expected_verdicts": [Verdict.SUPPORTED],
    },
    {
        "name": "Extra sick-leave detail",
        "reference": "Employees receive 20 days of annual leave.",
        "answer": (
            "Employees receive 20 days of annual leave and "
            "10 days of sick leave."
        ),
        "expected_verdicts": [Verdict.PARTIALLY_SUPPORTED],
    },
    {
        "name": "Mismatched leave allowance",
        "reference": "Employees receive 20 days of annual leave.",
        "answer": "Employees receive 25 days of annual leave.",
        "expected_verdicts": [Verdict.UNSUPPORTED],
    },
]
