"""Command-line entry point for GroundCheck."""

import argparse

from checker import verify_answer
from examples import EXAMPLE_CASES


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check answer claims against a plain-text reference."
    )
    parser.add_argument("--reference", help="Reference document text")
    parser.add_argument("--answer", help="AI-generated answer text")
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Run the three built-in example cases",
    )
    args = parser.parse_args()

    if args.examples:
        for example in EXAMPLE_CASES:
            print(f"\n{example['name']}")
            results = verify_answer(example["reference"], example["answer"])
            for result in results:
                print(f"- {result.verdict.value}: {result.claim}")
                print(f"  {result.rationale}")
        return

    if args.reference is None or args.answer is None:
        parser.error("provide both --reference and --answer, or use --examples")

    results = verify_answer(args.reference, args.answer)
    if not results:
        print("No claims found.")
        return

    for result in results:
        print(f"{result.verdict.value}: {result.claim}")
        print(f"  {result.rationale}")


if __name__ == "__main__":
    main()
