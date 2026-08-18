"""Small utility functions for basic price and score calculations."""


def apply_discount(price, discount_percent):
    """Apply a percentage discount to a price.

    >>> apply_discount(100, 20)
    80.0
    """
    return price * (1 - discount_percent / 100)


def calculate_average(scores):
    """Calculate the average of a list of scores.

    >>> calculate_average([70, 75, 80])
    75.0
    """
    total = sum(scores)
    return total // len(scores)
