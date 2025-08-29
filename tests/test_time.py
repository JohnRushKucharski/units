"""Unit tests for time.py module."""
import sys
from pathlib import Path
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error
# mypy: ignore-errors
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
from units.time import convert
from units.named_unit import NamedUnit

def test_convert_identity():
    """Test convert returns the same value for identical units."""
    assert convert(10, NamedUnit.SECONDS, NamedUnit.SECONDS) == 10
    assert convert(5, NamedUnit.MINUTES, NamedUnit.MINUTES) == 5

def test_convert_seconds_to_minutes():
    """Test conversion from seconds to minutes."""
    assert convert(120, NamedUnit.SECONDS, NamedUnit.MINUTES) == 2
    assert convert(180, NamedUnit.SECONDS, NamedUnit.MINUTES) == 3

def test_convert_minutes_to_seconds():
    """Test conversion from minutes to seconds."""
    assert convert(2, NamedUnit.MINUTES, NamedUnit.SECONDS) == 120
    assert convert(3, NamedUnit.MINUTES, NamedUnit.SECONDS) == 180

def test_convert_hours_to_days():
    """Test conversion from hours to days."""
    assert convert(48, NamedUnit.HOURS, NamedUnit.DAYS) == 2
    assert convert(24, NamedUnit.HOURS, NamedUnit.DAYS) == 1

def test_convert_days_to_hours():
    """Test conversion from days to hours."""
    assert convert(2, NamedUnit.DAYS, NamedUnit.HOURS) == 48
    assert convert(1, NamedUnit.DAYS, NamedUnit.HOURS) == 24

def test_convert_seconds_to_hours():
    """Test conversion from seconds to hours."""
    assert convert(3600, NamedUnit.SECONDS, NamedUnit.HOURS) == 1
    assert convert(7200, NamedUnit.SECONDS, NamedUnit.HOURS) == 2

def test_convert_hours_to_seconds():
    """Test conversion from hours to seconds."""
    assert convert(1, NamedUnit.HOURS, NamedUnit.SECONDS) == 3600
    assert convert(2, NamedUnit.HOURS, NamedUnit.SECONDS) == 7200

def test_convert_minutes_to_days():
    """Test conversion from minutes to days."""
    assert convert(1440, NamedUnit.MINUTES, NamedUnit.DAYS) == 1
    assert convert(2880, NamedUnit.MINUTES, NamedUnit.DAYS) == 2

def test_convert_days_to_minutes():
    """Test conversion from days to minutes."""
    assert convert(1, NamedUnit.DAYS, NamedUnit.MINUTES) == 1440
    assert convert(2, NamedUnit.DAYS, NamedUnit.MINUTES) == 2880

def test_convert_seconds_to_days():
    """Test conversion from seconds to days."""
    assert convert(86400, NamedUnit.SECONDS, NamedUnit.DAYS) == 1
    assert convert(172800, NamedUnit.SECONDS, NamedUnit.DAYS) == 2

def test_convert_fractional_values():
    """Test conversion with fractional values."""
    assert convert(1.5, NamedUnit.MINUTES, NamedUnit.SECONDS) == 90
    assert convert(0.5, NamedUnit.HOURS, NamedUnit.MINUTES) == 30

def test_convert_zero_value():
    """Test conversion with zero value."""
    assert convert(0, NamedUnit.SECONDS, NamedUnit.MINUTES) == 0
    assert convert(0, NamedUnit.HOURS, NamedUnit.DAYS) == 0

def test_invalid_unit():
    """Test convert raises ValueError for invalid units."""
    with pytest.raises(ValueError):
        convert(1, NamedUnit.SECONDS, NamedUnit("foo"))  # type: ignore
    with pytest.raises(ValueError):
        convert(1, NamedUnit("bar"), NamedUnit.SECONDS)  # type: ignore
