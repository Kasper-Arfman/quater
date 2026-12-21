import pytest

from quater.numbers import format_number, is_partial_number, parse_number


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "0"),
        (1.0, "1"),
        (461.538461, "461.54"),
        (171.8, "171.8"),
        (-26.85, "-26.85"),
        (0.0012345, "0.0012345"),
        (0.00012345, "1.2345e-4"),
        (100_000, "100\u2009000"),
        (1_234_567.8, "1\u2009234\u2009568"),
        (6.02214076e23, "6.0221e23"),
    ],
)
def test_format(value, expected):
    assert format_number(value) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("12.5", 12.5),
        ("1,5", 1.5),
        ("1,234.5", 1234.5),
        ("1,234,567", 1234567),
        ("100\u2009000", 100_000),
        (".5", 0.5),
        ("-4", -4),
        ("1E-3", 0.001),
        ("", None),
        ("-", None),
        ("1e", None),
        ("1e999", None),
        ("nan", None),
        ("1_000", None),
    ],
)
def test_parse(text, expected):
    assert parse_number(text) == expected


def test_partial_numbers_can_be_typed():
    assert all(is_partial_number("-1.5e-3"[:i]) for i in range(8))
    assert not any(map(is_partial_number, ["1.2.3", "1-", "abc", "1e5.2"]))


@pytest.mark.parametrize("value", [461.54, 1e-7, 123456, -40, 0.05])
def test_formatted_numbers_can_be_read_back(value):
    assert parse_number(format_number(value)) == pytest.approx(value, rel=1e-4)
