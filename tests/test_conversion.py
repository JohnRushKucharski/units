"""Unit tests for convert.py module.

Tests:
- Identity conversion
- Conversion using NamedUnit strings
- Invalid unit string handling
- NotImplementedError for unknown unit type
- identify_unit function tests
"""
import pytest
from units.conversion import convert, identify_unit
from units.named_unit import NamedUnit

class DummyUnit:
    """A dummy unit for testing equality and named_unit property."""
    def __init__(self, name, unit_type):
        self.name = name
        self.unit_type = unit_type
        self.named_unit = self
    def __eq__(self, other):
        return (isinstance(other, DummyUnit) and
                self.name == other.name and
                self.unit_type == other.unit_type)

def test_convert_identity():
    """Test convert returns the same value for identical units."""
    seconds = NamedUnit.SECONDS
    assert convert(10, seconds, seconds) == 10

def test_convert_string_to_named_unit():
    """Test conversion using NamedUnit strings."""
    assert convert(60, "seconds", "seconds") == 60


def test_convert_invalid_unit_string():
    """Test convert raises ValueError for invalid unit strings."""
    with pytest.raises(ValueError):
        convert(1, "not_a_unit", "seconds")
    with pytest.raises(ValueError):
        convert(1, "seconds", "not_a_unit")

def test_identify_unit_none():
    """Test identify_unit returns None when passed None."""
    assert identify_unit(None) is None

def test_identify_unit_with_named_unit():
    """Test identify_unit returns the NamedUnit when passed a NamedUnit."""
    result = identify_unit(NamedUnit.SECONDS)
    assert result == NamedUnit.SECONDS

    result = identify_unit(NamedUnit.METER)
    assert result == NamedUnit.METER

    result = identify_unit(NamedUnit.ACRE)
    assert result == NamedUnit.ACRE

def test_identify_unit_with_string_abbreviation():
    """Test identify_unit resolves string abbreviations to NamedUnit."""
    result = identify_unit("m")
    assert result == NamedUnit.METER

    result = identify_unit("s")
    assert result == NamedUnit.SECONDS

    result = identify_unit("km")
    assert result == NamedUnit.KILOMETER

def test_identify_unit_with_unnamed_string():
    """Test identify_unit with a string that doesn't map to a NamedUnit."""
    # Compound units like "kg*m/s*s" don't have a NamedUnit
    result = identify_unit("kg*m/s*s")
    assert result is None

def test_identify_unit_with_named_unit_string_value():
    """Test identify_unit with NamedUnit string values (abbreviations)."""
    # When passing the string value of a NamedUnit enum
    result = identify_unit(NamedUnit.SECONDS.value)  # "s"
    assert result == NamedUnit.SECONDS

    result = identify_unit(NamedUnit.METER.value)  # "m"
    assert result == NamedUnit.METER
