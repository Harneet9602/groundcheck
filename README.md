# GroundCheck

A lightweight, dependency-free Python tool that checks whether claims in an AI-generated answer are supported by a reference document.

GroundCheck evaluates an answer sentence by sentence and assigns one of three verdicts, along with a short explanation.

## Verdicts

- **Supported:** Every detected component matches the reference.
- **Partially supported:** At least one component matches, but another is missing or mismatched.
- **Unsupported:** No detected component matches the reference.

## How it works

The checker follows a simple deterministic approach:

1. `split_claims` separates the answer into individual sentences.
2. `_tokens` extracts words and numbers from the text.
3. `_split_components` separates obvious additional facts joined by words such as "and" and "but".
4. `_is_supported` compares the ordered tokens of each component against the reference and performs a basic negation check.
5. `verify_claim` combines the component-level results into an overall verdict.
6. `verify_answer` applies the verification process to the complete answer.

The implementation also normalizes commas in numbers, so differently formatted numbers such as `$1,200` and `$1200` can be matched.

## Example

**Reference:**

> Employees receive 20 days of annual leave.

**AI-generated answer:**

> Employees receive 20 days of annual leave and 10 days of sick leave.

**Result:**

```text
Partially supported

Supported component(s):
Employees receive 20 days of annual leave.

Not found or mismatched:
10 days of sick leave.
```

The checker identifies the supported information while flagging the additional detail that is absent from the reference.

## Project structure

```text
groundcheck/
│
├── checker.py       # Claim splitting and verification logic
├── main.py          # Command-line interface
├── examples.py      # Three example cases
├── test_checker.py  # Automated unit tests
├── README.md        # Project documentation
└── .gitignore       # Files excluded from Git
```

## Getting started

**Requirements:** Python 3. No third-party packages or paid APIs are required.

### Run automated tests

```bash
python -m unittest -v
```

### Run the built-in examples

```bash
python main.py --examples
```

### Check a custom answer

```bash
python main.py --reference "Employees receive 20 days of annual leave." --answer "Employees receive 20 days of annual leave and 10 days of sick leave."
```

## Testing

The project includes nine automated tests covering:

- Empty answers and sentence splitting.
- Expected verdicts for the example cases.
- Additional unsupported facts in otherwise supported sentences.
- Number formatting and numerical mismatches.
- Reversed word order.
- Basic negation handling.

All nine tests pass.

## Limitations and future improvements

GroundCheck is a lexical matching baseline, not a semantic fact-checking system.

Its current approach has several limitations:

- It may fail to recognise paraphrases that express the same meaning using different words.
- Splitting on conjunctions such as "and" or "but" can incorrectly separate phrases that do not represent independent facts.
- Basic negation handling may not capture more complex sentence structures.
- Matching words and numbers does not guarantee that a claim is factually correct.

With more time, I would explore Natural Language Inference (NLI) to improve semantic understanding and evaluate the checker against a larger and more diverse test dataset.

## Design approach

I chose a deterministic, dependency-free baseline to keep the project simple, explainable and runnable locally without external API calls. The focus was on building a working claim-verification pipeline, testing common matching failures and documenting where the approach falls short.
