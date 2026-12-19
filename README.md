# GroundCheck

GroundCheck is a small, dependency-free Python project that compares claims in
an AI-generated answer with a plain-text reference. It returns one verdict and
a short rationale per sentence:

- **Supported** - every detected component matches the reference.
- **Partially supported** - at least one component matches and another does not.
- **Unsupported** - no detected component matches.

## How it works

`split_claims` separates an answer into sentences. The verifier splits obvious
facts joined by "and" or "but" and compares ordered word and number tokens with
the reference. Commas inside numbers are normalized, and basic negation is
checked.

This is a deterministic lexical baseline, not semantic fact-checking. It can
miss paraphrases, and conjunction splitting can misread phrases where "and"
does not join separate facts. Token matching does not establish truth. Treat
the results as an explainable heuristic, not a guarantee.

## Run

No paid API or third-party package is needed. With Python installed, run the
tests from this directory:

```powershell
python -m unittest -v
```

Check text passed on the command line:

```powershell
python main.py --reference "Employees receive 20 days of annual leave." --answer "Employees receive 20 days of annual leave and 10 days of sick leave."
```

Run the three built-in examples:

```powershell
python main.py --examples
```

The Python API is also available directly:

```python
from checker import split_claims, verify_answer

claims = split_claims("The plan costs $12 per month. It includes 5 GB of data.")
results = verify_answer(
    "The plan costs $12 per month and includes 5 GB of data.",
    "The plan costs $12 per month. It includes 5 GB of data.",
)
```
