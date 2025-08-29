"""Unit tests for length.py module.

Conversions between SI and imperial units based on conversions defined in: 
    www.isa.org Unit Conversion Tables.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
# mypy: ignore-errors
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import # mypy: ignore-missing-imports
from units.length import convert
from units.named_unit import NamedUnit


def test_convert_identity():
    """Test convert returns the same value for identical units."""
    assert convert(10, NamedUnit.METER, NamedUnit.METER) == 10


def test_convert_meters_to_kilometers():
    """Test conversion from meters to kilometers."""
    assert convert(1000, NamedUnit.METER, NamedUnit.KILOMETER) == 1


def test_convert_kilometers_to_meters():
    """Test conversion from kilometers to meters."""
    assert convert(2, NamedUnit.KILOMETER, NamedUnit.METER) == 2000


def test_convert_inches_to_feet_and_back():
    """Test conversion between inches and feet."""
    assert pytest.approx(convert(12, NamedUnit.INCH, NamedUnit.FOOT)) == 1
    assert pytest.approx(convert(1, NamedUnit.FOOT, NamedUnit.INCH)) == 12


def test_inches_to_centimeters_and_back():
    """Test conversion between inches and centimeters (1 in == 2.54 cm)."""
    # 1 inch -> 2.54 cm
    assert pytest.approx(convert(1, NamedUnit.INCH, NamedUnit.CENTIMETER), rel=1e-12) == 2.54
    # 2.54 cm -> 1 inch
    assert pytest.approx(convert(2.54, NamedUnit.CENTIMETER, NamedUnit.INCH), rel=1e-12) == 1


def test_feet_to_meters_and_back():
    """Test conversion between feet and meters (1 ft == 0.3048 m)."""
    assert pytest.approx(convert(1, NamedUnit.FOOT, NamedUnit.METER), rel=1e-12) == 0.3048
    assert pytest.approx(convert(0.3048, NamedUnit.METER, NamedUnit.FOOT), rel=1e-12) == 1


def test_yards_to_meters_and_back():
    """Test conversion between yards and meters (1 yd == 0.9144 m)."""
    assert pytest.approx(convert(1, NamedUnit.YARD, NamedUnit.METER), rel=1e-12) == 0.9144
    assert pytest.approx(convert(0.9144, NamedUnit.METER, NamedUnit.YARD), rel=1e-12) == 1


def test_miles_to_kilometers_and_back():
    """Test conversion between miles and kilometers (1 mi == 1.609344 km)."""
    assert pytest.approx(convert(1, NamedUnit.MILE, NamedUnit.KILOMETER), rel=1e-12) == 1.609344
    assert pytest.approx(convert(1.609344, NamedUnit.KILOMETER, NamedUnit.MILE), rel=1e-12) == 1


def test_millimeters_to_inches():
    """Test conversion from millimeters to inches."""
    assert pytest.approx(convert(25.4, NamedUnit.MILLIMETER, NamedUnit.INCH), rel=1e-12) == 1

def test_centimeters_to_feet():
    """Test conversion from centimeters to feet."""
    assert pytest.approx(convert(30.48, NamedUnit.CENTIMETER, NamedUnit.FOOT), rel=1e-12) == 1

def test_kilometers_to_miles():
    """Test conversion from kilometers to miles."""
    assert pytest.approx(convert(1.609344, NamedUnit.KILOMETER, NamedUnit.MILE), rel=1e-12) == 1

def test_yards_to_feet():
    """Test conversion from yards to feet."""
    assert convert(1, NamedUnit.YARD, NamedUnit.FOOT) == 3
    assert convert(2, NamedUnit.YARD, NamedUnit.FOOT) == 6

def test_miles_to_feet():
    """Test conversion from miles to feet."""
    assert convert(1, NamedUnit.MILE, NamedUnit.FOOT) == 5280

def test_convert_zero_value():
    """Test conversion with zero value."""
    assert convert(0, NamedUnit.METER, NamedUnit.FOOT) == 0
    assert convert(0, NamedUnit.INCH, NamedUnit.CENTIMETER) == 0

def test_convert_fractional_values():
    """Test conversion with fractional values."""
    assert pytest.approx(convert(0.5, NamedUnit.METER, NamedUnit.CENTIMETER)) == 50
    assert pytest.approx(convert(1.5, NamedUnit.FOOT, NamedUnit.INCH)) == 18

def test_invalid_unit():
    """Test convert raises ValueError for invalid units."""
    with pytest.raises(ValueError):
        convert(1, NamedUnit.METER, NamedUnit("foo"))  # type: ignore
    with pytest.raises(ValueError):
        convert(1, NamedUnit("bar"), NamedUnit.METER)  # type: ignore
