"""Unit tests for area.py module."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
# mypy: ignore-errors
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import  # mypy: ignore-missing-imports
from units.area import convert
from units.named_unit import NamedUnit


def test_convert_identity():
    """Identity conversion for area units."""
    assert convert(10, NamedUnit.SQUARE_METER, NamedUnit.SQUARE_METER) == 10


def test_square_meters_to_square_kilometers():
    """Convert square meters to square kilometers."""
    assert convert(1_000_000, NamedUnit.SQUARE_METER, NamedUnit.SQUARE_KILOMETER) == 1


def test_square_inch_to_square_centimeter_and_back():
    """Test conversion between square inches and square centimeters (1 in^2 = 6.4516 cm^2)."""
    assert pytest.approx(convert(1, NamedUnit.SQUARE_INCH,
                                 NamedUnit.SQUARE_CENTIMETER), rel=1e-12) == 6.4516
    assert pytest.approx(convert(6.4516, NamedUnit.SQUARE_CENTIMETER,
                                 NamedUnit.SQUARE_INCH), rel=1e-12) == 1


def test_acres_to_square_meters():
    """Test conversion from acres to square meters."""
    result = convert(1, NamedUnit.ACRE, NamedUnit.SQUARE_METER)
    assert pytest.approx(result, rel=1e-6) == 4046.8564224

def test_square_meters_to_acres():
    """Test conversion from square meters to acres."""
    result = convert(4046.8564224, NamedUnit.SQUARE_METER, NamedUnit.ACRE)
    assert pytest.approx(result, rel=1e-6) == 1

def test_square_feet_to_square_meters():
    """Test conversion from square feet to square meters."""
    result = convert(1, NamedUnit.SQUARE_FOOT, NamedUnit.SQUARE_METER)
    expected = 0.3048 * 0.3048
    assert pytest.approx(result, rel=1e-12) == expected

def test_square_yards_to_square_feet():
    """Test conversion from square yards to square feet."""
    assert convert(1, NamedUnit.SQUARE_YARD, NamedUnit.SQUARE_FOOT) == 9

def test_square_miles_to_acres():
    """Test conversion from square miles to acres."""
    assert pytest.approx(convert(1, NamedUnit.SQUARE_MILE, NamedUnit.ACRE), rel=1e-6) == 640

def test_convert_zero_value():
    """Test conversion with zero value."""
    assert convert(0, NamedUnit.SQUARE_METER, NamedUnit.SQUARE_FOOT) == 0
    assert convert(0, NamedUnit.ACRE, NamedUnit.SQUARE_METER) == 0

def test_convert_fractional_values():
    """Test conversion with fractional values."""
    assert pytest.approx(convert(0.5, NamedUnit.SQUARE_METER, NamedUnit.SQUARE_CENTIMETER)) == 5000

def test_invalid_area_unit():
    """Invalid area unit raises ValueError."""
    with pytest.raises(ValueError):
        convert(1, NamedUnit.SQUARE_METER, NamedUnit("foo"))  # type: ignore
    with pytest.raises(ValueError):
        convert(1, NamedUnit("bar"), NamedUnit.SQUARE_METER)  # type: ignore
