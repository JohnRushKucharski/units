"""Unit tests for convert.py module.

Tests:
- Identity conversion
- Conversion using NamedUnit strings
- Invalid unit string handling
- NotImplementedError for unknown unit type
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import  # mypy: ignore-missing-imports # type: ignore[misc]
# mypy: ignore-errors
from units.convert import convert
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

class UnknownUnit:
    """A unit with an unknown type for NotImplementedError test."""
    unit_type = "unknown"
    def __eq__(self, other):
        return isinstance(other, UnknownUnit)

def test_convert_not_implemented():
    """Test convert raises NotImplementedError for unknown unit type."""
    u1 = UnknownUnit()
    u2 = UnknownUnit()
    with pytest.raises(NotImplementedError):
        convert(1, u1, u2)  # type: ignore
