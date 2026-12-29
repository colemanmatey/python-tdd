"""Calculator tests"""

import pytest

from automated_testing.calculator import add


@pytest.mark.parametrize(
    "inputs, expected",
    [
        ((1, 2, 3, 4), 10),
        ((1, 2), 3),
        ((5, 5, 5), 15),
        ((0, 0, 0), 0),
        ((-1, -2, -3), -6),
        ((10,), 10),
        ((), 0),
    ]
)
def test_add_method_sums_up_all_arguments(
        inputs: tuple[int, ...],
        expected: int
) -> None:
    """All arguments must sum up"""
    assert add(*inputs) == expected


def test_add_method_rejects_non_numeric_arguments() -> None:
    """Reject non-numeric arguments"""
    with pytest.raises(ValueError):
        add('name', 2)  # type: ignore[arg-type]
