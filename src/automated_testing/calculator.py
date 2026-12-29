"""
Simple calculator
"""


def add(*args: int | float) -> int | float:
    """Return the sum of all arguments"""
    if any(isinstance(arg, str) for arg in args):
        raise ValueError
    return sum(args)
