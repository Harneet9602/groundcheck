"""Sentence splitting and rule-based claim verification for GroundCheck."""

import re
from dataclasses import dataclass
from enum import Enum
from typing import List


class Verdict(str, Enum):
    SUPPORTED = "Supported"
    PARTIALLY_SUPPORTED = "Partially supported"
    UNSUPPORTED = "Unsupported"


@dataclass(frozen=True)
class ClaimResult:
    claim: str
    verdict: Verdict
    rationale: str


_TOKEN_PATTERN = re.compile(r"\d[\d,]*(?:\.\d+)?|[a-z]+", re.IGNORECASE)
_COMPONENT_SEPARATOR = re.compile(r"\s+\b(?:and|but)\b\s+", re.IGNORECASE)
_NEGATION_PATTERN = re.compile(r"\b(?:no|not|never|without)\b", re.IGNORECASE)


def split_claims(answer: str) -> List[str]:
    """Split an answer into sentence-sized claims."""
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", answer.strip())
        if sentence.strip()
    ]


def _tokens(text: str) -> List[str]:
    """Return ordered tokens, normalizing commas inside numbers."""
    return [
        token.lower().replace(",", "")
        for token in _TOKEN_PATTERN.findall(text)
    ]


def _contains_tokens(reference_tokens: List[str], claim_tokens: List[str]) -> bool:
    """Require claim tokens to occur in order, allowing intervening words."""
    position = 0
    for token in reference_tokens:
        if token == claim_tokens[position]:
            position += 1
            if position == len(claim_tokens):
                return True
    return False


def _split_components(claim: str) -> List[str]:
    """Split obvious coordinated facts; this is intentionally not full NLP."""
    return [
        component.strip().rstrip(".,;:")
        for component in _COMPONENT_SEPARATOR.split(claim)
        if component.strip().rstrip(".,;:")
    ]


def _is_supported(component: str, reference_sentences: List[str]) -> bool:
    component_tokens = _tokens(component)
    if not component_tokens:
        return False

    component_is_negated = bool(_NEGATION_PATTERN.search(component))
    for sentence in reference_sentences:
        if bool(_NEGATION_PATTERN.search(sentence)) != component_is_negated:
            continue
        if _contains_tokens(_tokens(sentence), component_tokens):
            return True
    return False


def verify_claim(reference: str, claim: str) -> ClaimResult:
    """Verify one sentence-sized claim against a plain-text reference."""
    reference_sentences = split_claims(reference)
    components = _split_components(claim)
    component_results = [
        (component, _is_supported(component, reference_sentences))
        for component in components
    ]
    supported = [component for component, matched in component_results if matched]
    unsupported = [
        component for component, matched in component_results if not matched
    ]

    if not unsupported:
        return ClaimResult(
            claim=claim,
            verdict=Verdict.SUPPORTED,
            rationale="All detected components appear in the reference.",
        )
    if supported:
        return ClaimResult(
            claim=claim,
            verdict=Verdict.PARTIALLY_SUPPORTED,
            rationale=(
                f"Supported component(s): {'; '.join(supported)}. "
                f"Not found or mismatched: {'; '.join(unsupported)}."
            ),
        )
    return ClaimResult(
        claim=claim,
        verdict=Verdict.UNSUPPORTED,
        rationale=(
            "No detected component fully matches; one or more details may be "
            "absent or different, including numeric values."
        ),
    )


def verify_answer(reference: str, answer: str) -> List[ClaimResult]:
    """Split an answer into claims and return a verdict for each sentence."""
    return [verify_claim(reference, claim) for claim in split_claims(answer)]
