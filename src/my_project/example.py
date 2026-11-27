"""Example module: replace with your own code."""

from collections.abc import Sequence


def normalise(values: Sequence[float]) -> list[float]:
    """Scale values so they sum to 1.

    Args:
        values: Non-negative numbers.

    Returns:
        The values divided by their sum.

    Raises:
        ValueError: If the values sum to 0.
    """
    total = sum(values)
    if total == 0:
        raise ValueError("values sum to 0")
    return [v / total for v in values]
