"""Unit tests for unit.py module."""
import pytest

from units.unit import (Unit, factory,
                        parse_units, cancel_units, validate_part, same_unit_parts)
from units.named_unit import NamedUnit, Category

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

def test_unit_string_property():
    """Test unit_string property formats correctly."""
    # Numerator and denominator
    u1 = Unit(["kg", "m"], ["s", "s"])
    assert u1.unit_string == "kg*m/s*s"

    # Numerator only
    u2 = Unit(["m"], [])
    assert u2.unit_string == "m"

    # Denominator only
    u3 = Unit([], ["s"])
    assert u3.unit_string == "/s"

    # Empty
    u4 = Unit([], [])
    assert u4.unit_string == ""

def test_unit_named_unit_property():
    """Test named_unit property detection."""
    # Test with pre-set named unit
    u1 = Unit(named_unit=NamedUnit.SECONDS)
    assert u1.named_unit == NamedUnit.SECONDS

def test_unit_equality():
    """Test Unit equality and inequality."""
    u1 = Unit(["m"], ["s"])
    u2 = Unit(["m"], ["s"])
    u3 = Unit(["kg"], ["s"])
    assert u1 == u2
    assert u1 != u3

def test_unit_equality_with_named_unit():
    """Test Unit equality with NamedUnit."""
    u1 = Unit(["s"], [])
    assert u1 == NamedUnit.SECONDS
    assert u1 != NamedUnit.METER

def test_unit_equality_error():
    """Test Unit equality raises error for invalid types."""
    u1 = Unit(["m"], ["s"])
    with pytest.raises(NotImplementedError, match="Cannot compare Unit with"):
        u1 == "invalid"  # noqa: B015  # type: ignore # pylint: disable=pointless-statement
    with pytest.raises(NotImplementedError, match="Cannot compare Unit with"):
        u1 != "invalid"  # noqa: B015  # type: ignore # pylint: disable=pointless-statement

def test_unit_add_sub():
    """Test Unit addition and subtraction for same units."""
    u1 = Unit(["m"], ["s"])
    u2 = Unit(["m"], ["s"])
    assert u1 + u2 == u1
    assert u1 - u2 == u1

def test_unit_add_sub_with_named_unit():
    """Test Unit addition/subtraction with NamedUnit."""
    u1 = Unit(["s"], [])
    result = u1 + NamedUnit.SECONDS
    assert result == u1

def test_unit_add_sub_error():
    """Test Unit addition/subtraction error cases."""
    u1 = Unit(["m"], ["s"])
    u2 = Unit(["kg"], ["s"])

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
    u1 = Unit(["m"], ["s"])
    u2 = Unit(["s"], [])
    assert u1 * u2 == Unit(["m"], [])
    assert u1 / u2 == Unit(["m"], ["s", "s"])

def test_unit_mul_div_with_named_unit():
    """Test Unit multiplication/division with NamedUnit."""
    u1 = Unit(["m"], [])
    result = u1 * NamedUnit.METER
    assert result == Unit(["m", "m"], [])

def test_unit_mul_div_error():
    """Test Unit multiplication/division error cases."""
    u1 = Unit(["m"], ["s"])

    with pytest.raises(NotImplementedError, match="Cannot multiply Unit with"):
        u1 * "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement
    with pytest.raises(NotImplementedError, match="Cannot divide Unit with"):
        u1 / "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_unit_division_cancellation():
    """Test that division properly cancels units."""
    # m/s divided by m/s should result in no units
    u1 = Unit(["m"], ["s"])
    u2 = Unit(["m"], ["s"])
    result = u1 / u2
    assert result.numerator == [] #pylint: disable=use-implicit-booleaness-not-comparison
    assert result.denominator == [] #pylint: disable=use-implicit-booleaness-not-comparison

def test_unit_pow_invert():
    """Test Unit power and invert methods."""
    u = Unit(["m"], ["s"])
    assert u ** 2 == Unit(["m", "m"], ["s", "s"])
    assert u.invert() == Unit(["s"], ["m"])

def test_unit_pow_error():
    """Test Unit power with non-integer raises error."""
    u = Unit(["m"], ["s"])
    with pytest.raises(NotImplementedError, match="Fractional powers are not supported"):
        u ** 2.5  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_factory_named_unit():
    """Test factory creates Unit from NamedUnit abbreviation."""
    u = factory("s")
    assert isinstance(u, Unit)
    assert u.numerator == ["s"]
    assert u.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison
    assert u.named_unit == NamedUnit.SECONDS

def test_factory_complex():
    """Test factory creates Unit from complex abbreviation."""
    u = factory("kg*m*m/s*s*s")
    assert isinstance(u, Unit)
    assert u.numerator == ["kg", "m", "m"]
    assert u.denominator == ["s", "s", "s"]
    assert u.named_unit is None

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
    u = Unit(named_unit=NamedUnit.SECONDS)
    assert isinstance(u, Unit)
    assert u.numerator == ["s"]
    assert u.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison
    assert u.named_unit == NamedUnit.SECONDS


def test_unit_with_named_unit_retains_category():
    """Test that Units created from NamedUnit retain category information."""
    time_unit = factory(NamedUnit.SECONDS)
    length_unit = factory(NamedUnit.METER)
    area_unit = factory(NamedUnit.ACRE)

    assert time_unit.named_unit == NamedUnit.SECONDS
    assert length_unit.named_unit == NamedUnit.METER
    assert area_unit.named_unit == NamedUnit.ACRE


def test_compound_units_have_no_named_unit():
    """Test that compound units don't have a named_unit."""
    velocity = factory("m/s")
    force = factory("kg*m/s*s")

    assert velocity.named_unit is None
    assert force.named_unit is None


def test_unit_multiplication_creates_compound():
    """Test multiplying NamedUnits creates compound units."""
    m = factory(NamedUnit.METER)
    s = factory(NamedUnit.SECONDS)

    # m * m should create area-like unit
    area = m * m
    assert area.numerator == ["m", "m"]
    assert area.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison

    # m * s creates velocity-like unit
    result = m * s
    assert result.numerator == ["m", "s"]
    assert result.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison


def test_unit_division_different_units():
    """Test division of different unit types."""
    m = factory(NamedUnit.METER)
    s = factory(NamedUnit.SECONDS)
    km = factory(NamedUnit.KILOMETER)

    # m / s creates velocity
    velocity = m / s
    assert velocity.numerator == ["m"]
    assert velocity.denominator == ["s"]

    # km / m keeps both units (different abbreviations)
    ratio = km / m
    assert "km" in ratio.numerator
    assert "m" in ratio.denominator


def test_unit_category_property():
    """Test that Unit.category returns correct category from its NamedUnit."""
    # Units with NamedUnit should have a category
    time_unit = factory(NamedUnit.SECONDS)
    assert time_unit.category == Category.TIME

    length_unit = factory(NamedUnit.METER)
    assert length_unit.category == Category.LENGTH

    area_unit = factory(NamedUnit.ACRE)
    assert area_unit.category == Category.AREA

    volume_unit = factory(NamedUnit.LITER)
    assert volume_unit.category == Category.VOLUME

    # Compound units without NamedUnit should have None category
    compound = factory("kg*m/s*s")
    assert compound.category is None


def test_base_unit_property():
    """Test that Unit.base_unit returns correct base unit from its NamedUnit."""
    # NamedUnit with non-trivial base unit
    km = factory(NamedUnit.KILOMETER)
    assert km.base_unit == NamedUnit.METER

    # NamedUnit that is itself a base unit
    m = factory(NamedUnit.METER)
    assert m.base_unit == NamedUnit.METER

    # Compound unit should have None base_unit
    velocity = factory("m/s")
    assert velocity.base_unit is None


def test_factory_with_unit_name():
    """Test factory can create Unit from NamedUnit name string."""
    # Test with NamedUnit name
    u1 = factory("SECONDS")
    assert u1.named_unit == NamedUnit.SECONDS

    u2 = factory("meter")
    assert u2.named_unit == NamedUnit.METER


def test_named_unit_from_unit_string_no_match():
    """Test that non-matching unit strings result in None named_unit."""
    # Complex compound unit that doesn't match any NamedUnit
    u = factory("kg*m*m/s*s*s")
    assert u.named_unit is None
    assert u.numerator == ["kg", "m", "m"]
    assert u.denominator == ["s", "s", "s"]


def test_unit_multiplication_with_cancellation():
    """Test that multiplication properly cancels units."""
    # m/s * s/m should cancel to dimensionless
    velocity = factory("m/s")
    inverse = factory("s/m")
    result = velocity * inverse
    assert result.numerator == []  # pylint: disable=use-implicit-booleaness-not-comparison
    assert result.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison


def test_unit_power_zero():
    """Test that raising a unit to power 0 results in dimensionless."""
    u = Unit(["m"], ["s"])
    result = u ** 0
    assert result.numerator == []  # pylint: disable=use-implicit-booleaness-not-comparison
    assert result.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison


def test_compound_unit_recognition_square_meter():
    """Test that m*m is recognized as SQUARE_METER."""
    # Create from NamedUnit
    sq_m_named = factory(NamedUnit.SQUARE_METER)
    assert sq_m_named.unit_string == 'm*m'
    assert sq_m_named.named_unit == NamedUnit.SQUARE_METER

    # Create by multiplication
    m = factory(NamedUnit.METER)
    sq_m_mult = m * m
    assert sq_m_mult.unit_string == 'm*m'
    assert sq_m_mult.named_unit == NamedUnit.SQUARE_METER

    # Create from lists
    sq_m_list = Unit(['m', 'm'], [])
    assert sq_m_list.unit_string == 'm*m'
    assert sq_m_list.named_unit == NamedUnit.SQUARE_METER


def test_compound_unit_recognition_cubic_meter():
    """Test that m*m*m is recognized as CUBIC_METER."""
    m = factory(NamedUnit.METER)
    cubic_m = m * m * m
    assert cubic_m.unit_string == 'm*m*m'
    assert cubic_m.named_unit == NamedUnit.CUBIC_METER


def test_compound_unit_recognition_square_kilometer():
    """Test that km*km is recognized as SQUARE_KILOMETER."""
    km = factory(NamedUnit.KILOMETER)
    sq_km = km * km
    assert sq_km.unit_string == 'km*km'
    assert sq_km.named_unit == NamedUnit.SQUARE_KILOMETER


def test_compound_unit_not_recognized():
    """Test that compound units without NamedUnit remain unnamed."""
    # m/s has no NamedUnit
    m = factory(NamedUnit.METER)
    s = factory(NamedUnit.SECONDS)
    m_per_s = m / s
    assert m_per_s.unit_string == 'm/s'
    assert m_per_s.named_unit is None


def test_compound_unit_after_cancellation():
    """Test that units are recognized after cancellation."""
    # (m*m*s) / (m*s) should cancel to m and be recognized as METER
    numerator = Unit(['m', 'm', 's'], [])
    denominator = Unit(['m', 's'], [])
    result = numerator / denominator
    assert result.unit_string == 'm'
    assert result.named_unit == NamedUnit.METER
    assert result.numerator == ['m']
    assert result.denominator == []  # pylint: disable=use-implicit-booleaness-not-comparison
