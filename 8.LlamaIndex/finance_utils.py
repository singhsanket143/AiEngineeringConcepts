"""Small pure-Python financial and retrieval-evaluation helpers.

These functions deliberately do not depend on LlamaIndex, so the numerical
logic can be tested before introducing language models or vector databases.
"""
from decimal import Decimal
from typing import Sequence


def percentage_growth(previous_value: object, current_value: object) -> Decimal:
    """Return percentage change, rejecting an undefined zero baseline."""
    previous = Decimal(str(previous_value))
    current = Decimal(str(current_value))
    if previous == 0:
        raise ValueError("Percentage growth is undefined with a zero baseline")
    return (current / previous - Decimal("1")) * Decimal("100")


def operating_cash_flow_minus_capital_expenditure(
    operating_cash_flow: object,
    capital_expenditure: object,
) -> Decimal:
    """A *simplified classroom* free cash flow measure (not a universal definition)."""
    return Decimal(str(operating_cash_flow)) - Decimal(str(capital_expenditure))


def reciprocal_rank(source_ids: Sequence[str], expected_source_id: str) -> float:
    """1 / first 1-based rank of expected source, otherwise 0."""
    for position, source_id in enumerate(source_ids, start=1):
        if source_id == expected_source_id:
            return 1.0 / position
    return 0.0


def hit_at_k(source_ids: Sequence[str], expected_source_id: str, k: int) -> int:
    """Whether a labelled source is present among the top k results."""
    if k < 1:
        raise ValueError("k must be positive")
    return int(expected_source_id in source_ids[:k])
