"""Native angular units and explicit rational input conversion.

Source: सूर्यसिद्धान्त 1.28 (angular subdivisions), 1.11–12 (time).
A कला is an angular measure, whereas a scaled ordinate is a length in
units of the tabular circle. The two must not be interchanged merely
because both are represented by fractions. A प्राण is a time duration.

All functions return exact Fraction values; no implicit binary floating
point conversion is accepted. Strings such as '698.5' and Decimal values
are accepted so callers can retain decimal intent. Negative unwrapped
angles and durations are supported; normalization is always explicit.
"""
from decimal import Decimal
from fractions import Fraction
from typing import Union

Number = Union[int, str, Decimal, Fraction]
R = 3438
STEP = 225
QUADRANT = 5400
HALF = 10800
TURN = 21600
KALA_PER_DEGREE = 60
VIKALA_PER_KALA = 60
PRANA_PER_DAY = 21600


def rational(value: Number) -> Fraction:
    """Convert an exact input to Fraction; reject float, bool and nonfinite values.

    Raises TypeError for unsupported types and ValueError for invalid strings,
    nonfinite decimals or a zero denominator. Floats must be intentionally
    converted to decimal strings by the calling boundary, not by this library.
    """
    if isinstance(value, bool) or not isinstance(value, (int, str, Decimal, Fraction)):
        raise TypeError('expected int, decimal string, Decimal or Fraction')
    if isinstance(value, Decimal) and not value.is_finite():
        raise ValueError('nonfinite number')
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError('invalid rational input') from exc


def degrees_to_kala(degrees: Number) -> Fraction:
    """SS 1.28: multiply degree-sized भाग by 60; do not wrap the result."""
    return rational(degrees) * KALA_PER_DEGREE


def kala_to_degrees(kala: Number) -> Fraction:
    """SS 1.28: divide कला by 60, preserving sign and full revolutions."""
    return rational(kala) / KALA_PER_DEGREE


def normalize_kala(kala: Number) -> Fraction:
    """Return the unique cyclic representative in [0, 21600)."""
    return rational(kala) % TURN
