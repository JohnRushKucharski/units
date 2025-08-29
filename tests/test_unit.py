"""Unit tests for unit.py module."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import  # mypy: ignore-missing-imports
from units.unit import (Unit, factory, unit_from_named_unit, parse_units,
                        cancel_units, validate_part, same_unit_parts)
from units.named_unit import NamedUnit

# cSpell:ignore booleaness

def test_parse_units_simple():
    """Test parse_units with simple numerator only."""
    assert parse_units("m") == (["m"], [])
    assert parse_units("kg*m") == (["kg", "m"], [])

def test_parse_units_with_denominator():
    """Test parse_units with numerator and denominator."""
    assert parse_units("m/s") == (["m"], ["s"])
    assert parse_units("kg*m/s*s") == (["kg", "m"], ["s", "s"])

def test_parse_units_error():
    """Test parse_units raises ValueError for multiple division operators."""
    with pytest.raises(ValueError, match="Invalid unit.*Unit can have at most one"):
        parse_units("kg/m/s")

def test_cancel_units():
    """Test cancel_units removes matching units from numerator and denominator."""
    assert cancel_units(["m", "s"], ["s"]) == (["m"], [])
    assert cancel_units(["kg", "m", "s"], ["s", "m"]) == (["kg"], [])

def test_validate_part():
    """Test validate_part raises ValueError for invalid units."""
    with pytest.raises(ValueError, match="Invalid units"):
        validate_part(["kg*m"])
    with pytest.raises(ValueError, match="Invalid units"):
        validate_part(["kg/s"])
    # Valid case should not raise
    validate_part(["kg", "m", "s"])

def test_same_unit_parts():
    """Test same_unit_parts correctly compares unit parts."""
    assert same_unit_parts(["m", "s"], ["s", "m"])
    assert same_unit_parts(["kg"], ["kg"])
    assert not same_unit_parts(["m", "s"], ["m", "kg"])
    assert not same_unit_parts(["m"], ["m", "s"])

def test_unit_constructor_public_call_error():
    """Test Unit constructor raises error when called publicly."""
    with pytest.raises(ValueError, match="Use unit.factory"):
        Unit(["m"], ["s"])
    # Should work with is_public_call=False
    u = Unit(["m"], ["s"], is_public_call=False)
    assert u.numerator == ["m"]
    assert u.denominator == ["s"]

def test_unit_string_property():
    """Test unit_string property formats correctly."""
    # Numerator and denominator
    u1 = Unit(["kg", "m"], ["s", "s"], is_public_call=False)
    assert u1.unit_string == "kg*m/s*s"

    # Numerator only
    u2 = Unit(["m"], [], is_public_call=False)
    assert u2.unit_string == "m"

    # Denominator only
    u3 = Unit([], ["s"], is_public_call=False)
    assert u3.unit_string == "/s"

    # Empty
    u4 = Unit([], [], is_public_call=False)
    assert u4.unit_string == ""

def test_unit_named_unit_property():
    """Test named_unit property detection."""
    # Test with pre-set named unit
    u1 = Unit(["s"], [], named_unit=NamedUnit.SECONDS, is_public_call=False)
    assert u1.named_unit == NamedUnit.SECONDS

    # Test detection of matching named unit
    u2 = Unit(["m"], [], is_public_call=False)
    assert u2.named_unit == NamedUnit.METER

    # Test non-matching unit
    u3 = Unit(["unknown"], [], is_public_call=False)
    assert u3.named_unit is None

def test_unit_equality():
    """Test Unit equality and inequality."""
    u1 = Unit(["m"], ["s"], is_public_call=False)
    u2 = Unit(["m"], ["s"], is_public_call=False)
    u3 = Unit(["kg"], ["s"], is_public_call=False)
    assert u1 == u2
    assert u1 != u3

def test_unit_equality_with_named_unit():
    """Test Unit equality with NamedUnit."""
    u1 = Unit(["s"], [], is_public_call=False)
    assert u1 == NamedUnit.SECONDS
    assert u1 != NamedUnit.METER

def test_unit_equality_error():
    """Test Unit equality raises error for invalid types."""
    u1 = Unit(["m"], ["s"], is_public_call=False)
    with pytest.raises(NotImplementedError, match="Cannot compare Unit with"):
        u1 == "invalid"  # noqa: B015  # type: ignore # pylint: disable=pointless-statement
    with pytest.raises(NotImplementedError, match="Cannot compare Unit with"):
        u1 != "invalid"  # noqa: B015  # type: ignore # pylint: disable=pointless-statement

def test_unit_add_sub():
    """Test Unit addition and subtraction for same units."""
    u1 = Unit(["m"], ["s"], is_public_call=False)
    u2 = Unit(["m"], ["s"], is_public_call=False)
    assert u1 + u2 == u1
    assert u1 - u2 == u1

def test_unit_add_sub_with_named_unit():
    """Test Unit addition/subtraction with NamedUnit."""
    u1 = Unit(["s"], [], is_public_call=False)
    result = u1 + NamedUnit.SECONDS
    assert result == u1

def test_unit_add_sub_error():
    """Test Unit addition/subtraction error cases."""
    u1 = Unit(["m"], ["s"], is_public_call=False)
    u2 = Unit(["kg"], ["s"], is_public_call=False)

    # Different units
    with pytest.raises(ValueError, match="Cannot add units"):
        u1 + u2  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement
    with pytest.raises(ValueError, match="Cannot subtract units"):
        u1 - u2  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

    # Invalid types
    with pytest.raises(NotImplementedError, match="Cannot add Unit with"):
        u1 + "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement
    with pytest.raises(NotImplementedError, match="Cannot subtract Unit with"):
        u1 - "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_unit_mul_div():
    """Test Unit multiplication and division."""
    u1 = Unit(["m"], ["s"], is_public_call=False)
    u2 = Unit(["s"], [], is_public_call=False)
    assert u1 * u2 == Unit(["m", "s"], ["s"], is_public_call=False)
    assert u1 / u2 == Unit(["m"], ["s", "s"], is_public_call=False)

def test_unit_mul_div_with_named_unit():
    """Test Unit multiplication/division with NamedUnit."""
    u1 = Unit(["m"], [], is_public_call=False)
    result = u1 * NamedUnit.METER
    assert result == Unit(["m", "m"], [], is_public_call=False)

def test_unit_mul_div_error():
    """Test Unit multiplication/division error cases."""
    u1 = Unit(["m"], ["s"], is_public_call=False)

    with pytest.raises(NotImplementedError, match="Cannot multiply Unit with"):
        u1 * "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement
    with pytest.raises(NotImplementedError, match="Cannot divide Unit with"):
        u1 / "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_unit_division_cancellation():
    """Test that division properly cancels units."""
    # m/s divided by m/s should result in no units
    u1 = Unit(["m"], ["s"], is_public_call=False)
    u2 = Unit(["m"], ["s"], is_public_call=False)
    result = u1 / u2
    assert result.numerator == []
    assert result.denominator == []

def test_unit_pow_invert():
    """Test Unit power and invert methods."""
    u = Unit(["m"], ["s"], is_public_call=False)
    assert u ** 2 == Unit(["m", "m"], ["s", "s"], is_public_call=False)
    assert u.invert() == Unit(["s"], ["m"], is_public_call=False)

def test_unit_pow_error():
    """Test Unit power with non-integer raises error."""
    u = Unit(["m"], ["s"], is_public_call=False)
    with pytest.raises(NotImplementedError, match="Cannot raise unit to non-integer power"):
        u ** 2.5  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_factory_named_unit():
    """Test factory creates Unit from NamedUnit abbreviation."""
    u = factory("s")
    assert isinstance(u, Unit)
    assert u.numerator == ["s"]
    assert u.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison

def test_factory_complex():
    """Test factory creates Unit from complex abbreviation."""
    u = factory("kg*m*m/s*s*s")
    assert isinstance(u, Unit)
    assert u.numerator == ["kg", "m", "m"]
    assert u.denominator == ["s", "s", "s"]

def test_factory_with_named_unit_enum():
    """Test factory with NamedUnit enum input."""
    u = factory(NamedUnit.SECONDS)
    assert isinstance(u, Unit)
    assert u.named_unit == NamedUnit.SECONDS
    assert u.numerator == ["s"]

def test_unit_from_abbreviation_error():
    """Test unit_from_abbreviation with invalid input."""
    # Test multiple division operators
    with pytest.raises(ValueError, match="Invalid unit.*Unit can have at most one"):
        factory("kg/m/s")

def test_unit_from_named_unit():
    """Test unit_from_named_unit creates correct Unit from NamedUnit."""
    u = unit_from_named_unit(NamedUnit.SECONDS)
    assert isinstance(u, Unit)
    assert u.numerator == ["s"]
    assert u.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison
    assert u.named_unit == NamedUnit.SECONDS
