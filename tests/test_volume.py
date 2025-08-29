"""Unit tests for volume.py module."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import  # mypy: ignore-missing-imports
from units.volume import convert
from units.named_unit import NamedUnit


def test_convert_identity():
    """Identity conversion for volume units."""
    assert convert(10, NamedUnit.CUBIC_METER, NamedUnit.CUBIC_METER) == 10


def test_cubic_meters_to_liters():
    """Convert cubic meters to liters (1 m³ = 1000 L)."""
    assert convert(1, NamedUnit.CUBIC_METER, NamedUnit.LITER) == 1000


def test_liters_to_cubic_meters():
    """Convert liters to cubic meters (1000 L = 1 m³)."""
    assert convert(1000, NamedUnit.LITER, NamedUnit.CUBIC_METER) == 1


def test_gallons_to_liters():
    """Convert US gallons to liters (1 gal ≈ 3.785 L)."""
    assert pytest.approx(convert(1, NamedUnit.GALLON, NamedUnit.LITER), rel=1e-6) == 3.785411784


def test_acre_foot_to_cubic_meters():
    """Convert acre-feet to cubic meters (1 AF ≈ 1233.48 m³)."""
    result = convert(1, NamedUnit.ACRE_FOOT, NamedUnit.CUBIC_METER)
    assert pytest.approx(result, rel=1e-6) == 1233.48183754752


def test_cubic_inches_to_cubic_centimeters():
    """Test conversion from cubic inches to cubic centimeters."""
    result = convert(1, NamedUnit.CUBIC_INCH, NamedUnit.CUBIC_CENTIMETER)
    assert pytest.approx(result, rel=1e-6) == 16.387064

def test_cubic_feet_to_cubic_meters():
    """Test conversion from cubic feet to cubic meters."""
    result = convert(1, NamedUnit.CUBIC_FOOT, NamedUnit.CUBIC_METER)
    expected = 0.3048 ** 3
    assert pytest.approx(result, rel=1e-12) == expected

def test_cubic_yards_to_cubic_feet():
    """Test conversion from cubic yards to cubic feet."""
    assert pytest.approx(convert(1, NamedUnit.CUBIC_YARD, NamedUnit.CUBIC_FOOT), rel=1e-12) == 27

def test_liters_to_gallons():
    """Test conversion from liters to US gallons."""
    assert pytest.approx(convert(3.785411784, NamedUnit.LITER, NamedUnit.GALLON), rel=1e-6) == 1

def test_cubic_meters_to_acre_feet():
    """Test conversion from cubic meters to acre-feet."""
    result = convert(1233.48183754752, NamedUnit.CUBIC_METER, NamedUnit.ACRE_FOOT)
    assert pytest.approx(result, rel=1e-6) == 1

def test_acre_feet_to_gallons():
    """Test conversion from acre-feet to gallons."""
    expected = 1233.48183754752 / 0.003785411784  # AF to m³ to gallons
    assert pytest.approx(convert(1, NamedUnit.ACRE_FOOT, NamedUnit.GALLON), rel=1e-6) == expected

def test_convert_zero_value():
    """Test conversion with zero value."""
    assert convert(0, NamedUnit.CUBIC_METER, NamedUnit.LITER) == 0
    assert convert(0, NamedUnit.GALLON, NamedUnit.LITER) == 0

def test_convert_fractional_values():
    """Test conversion with fractional values."""
    assert pytest.approx(convert(0.5, NamedUnit.CUBIC_METER, NamedUnit.LITER)) == 500
    assert pytest.approx(convert(1.5, NamedUnit.LITER, NamedUnit.CUBIC_CENTIMETER)) == 1500

def test_invalid_volume_unit():
    """Invalid volume unit raises ValueError."""
    with pytest.raises(ValueError):
        convert(1, NamedUnit.CUBIC_METER, NamedUnit("foo"))  # type: ignore
    with pytest.raises(ValueError):
        convert(1, NamedUnit("bar"), NamedUnit.CUBIC_METER)  # type: ignore
