"""Unit tests for categories.py module."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
from units.categories import TIME_UNITS, UNIT_CATEGORIES, CONVERSION_FUNCTIONS
from units.named_unit import NamedUnit


def test_time_units_contents():
    """Test TIME_UNITS contains all expected NamedUnit values."""
    expected = {NamedUnit.SECONDS, NamedUnit.MINUTES, NamedUnit.HOURS, NamedUnit.DAYS}
    assert TIME_UNITS == expected


def test_unit_categories_time():
    """Test UNIT_CATEGORIES['TIME'] is TIME_UNITS."""
    assert 'TIME' in UNIT_CATEGORIES
    assert UNIT_CATEGORIES['TIME'] == TIME_UNITS


def test_conversion_functions_time():
    """Test CONVERSION_FUNCTIONS['TIME'] is callable and matches time.convert signature."""
    assert 'TIME' in CONVERSION_FUNCTIONS
    assert callable(CONVERSION_FUNCTIONS['TIME'])

    # Check that the function can convert seconds to minutes
    result = CONVERSION_FUNCTIONS['TIME'](120, NamedUnit.SECONDS, NamedUnit.MINUTES)
    assert result == 2

    # Check that the function can convert minutes to seconds
    result = CONVERSION_FUNCTIONS['TIME'](2, NamedUnit.MINUTES, NamedUnit.SECONDS)
    assert result == 120
