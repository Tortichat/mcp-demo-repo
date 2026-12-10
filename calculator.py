"""Small utility functions for basic price and score calculations."""


def apply_discount(price, discount_percent):
    """Apply a percentage discount to a price.

    Raises ValueError if ``price`` is negative or ``discount_percent`` is
    outside the range 0-100 (NaN values are rejected as well).

    >>> apply_discount(100, 20)
    80.0
    """
    if not price >= 0:
        raise ValueError("price must be non-negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return price * (1 - discount_percent / 100)


def calculate_average(scores):
    """Calculate the average of an iterable of scores.

    Raises ValueError if ``scores`` is empty.

    >>> calculate_average([70, 75, 80])
    75.0
    """
    scores = list(scores)
    if not scores:
        raise ValueError("scores must not be empty")
    return sum(scores) / len(scores)
