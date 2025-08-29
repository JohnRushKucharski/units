"""Unit tests for quantity.py module."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
# pylint: disable=wrong-import-position
import pytest  # noqa: F401  # type: ignore  # pylint: disable=import-error,unused-import  # mypy: ignore-missing-imports
# mypy: ignore-errors
from units.quantity import Quantity
from units.unit import factory
from units.named_unit import NamedUnit


def test_quantity_equality():
    """Test Quantity equality and inequality."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))
    q3 = Quantity(5, factory(NamedUnit.SECONDS))
    assert q1 == q2
    assert q1 != q3
    assert q1 == 10
    assert q3 != 10

def test_quantity_equality_edge_cases():
    """Test Quantity equality with different numeric types and edge cases."""
    q1 = Quantity(10.0, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))
    q3 = Quantity(10, factory(NamedUnit.MINUTES))

    # Same value, same unit, different numeric types
    assert q1 == q2

    # Same value, different units
    assert q1 != q3

    # Test with zero
    q_zero1 = Quantity(0, factory(NamedUnit.SECONDS))
    q_zero2 = Quantity(0.0, factory(NamedUnit.SECONDS))
    assert q_zero1 == q_zero2
    assert q_zero1 == 0

    # Test with negative values
    q_neg = Quantity(-5, factory(NamedUnit.SECONDS))
    assert q_neg == -5
    assert q_neg != 5

def test_quantity_inequality_explicit():
    """Test Quantity __ne__ method explicitly."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))
    q3 = Quantity(5, factory(NamedUnit.SECONDS))

    # Same quantities
    assert q1 == q2  # Use positive assertion instead of not (q1 != q2)

    # Different quantities
    assert q1 != q3

    # With numbers
    assert q1 == 10  # Use positive assertion instead of not (q1 != 10)
    assert q1 != 5

def test_quantity_addition():
    """Test addition of Quantities and with numbers."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(5, factory(NamedUnit.SECONDS))
    result = q1 + q2
    assert result == Quantity(15, factory(NamedUnit.SECONDS))
    result2 = q1 + 5
    assert result2 == Quantity(15, factory(NamedUnit.SECONDS))
    with pytest.raises(ValueError):
        q1 + Quantity(1, factory(NamedUnit.MINUTES))  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement, expression-not-assigned

def test_quantity_addition_edge_cases():
    """Test addition edge cases and error conditions."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))

    # Addition with different numeric types
    result1 = q1 + 5.5
    assert result1.value == 15.5

    # Addition with zero
    result2 = q1 + 0
    assert result2 == q1

    # Addition with negative numbers
    result3 = q1 + (-3)
    assert result3.value == 7

    # Invalid type error
    with pytest.raises(NotImplementedError, match="Cannot add Quantity with"):
        q1 + "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_subtraction():
    """Test subtraction of Quantities and with numbers."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(5, factory(NamedUnit.SECONDS))
    result = q1 - q2
    assert result == Quantity(5, factory(NamedUnit.SECONDS))
    result2 = q1 - 5
    assert result2 == Quantity(5, factory(NamedUnit.SECONDS))
    with pytest.raises(ValueError):
        q1 - Quantity(1, factory(NamedUnit.MINUTES))  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement, expression-not-assigned

def test_quantity_subtraction_edge_cases():
    """Test subtraction edge cases and error conditions."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))

    # Subtraction with different numeric types
    result1 = q1 - 2.5
    assert result1.value == 7.5

    # Subtraction resulting in zero
    result2 = q1 - 10
    assert result2.value == 0

    # Subtraction resulting in negative
    result3 = q1 - 15
    assert result3.value == -5

    # Invalid type error
    with pytest.raises(NotImplementedError, match="Cannot subtract Quantity with"):
        q1 - "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_multiplication():
    """Test multiplication of Quantities and with numbers."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(2, factory(NamedUnit.SECONDS))
    result = q1 * q2
    assert result.value == 20
    result2 = q1 * 3
    assert result2.value == 30
    with pytest.raises(NotImplementedError):
        q1 * "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_multiplication_edge_cases():
    """Test multiplication edge cases and unit combinations."""
    q1 = Quantity(5, factory(NamedUnit.METER))
    q2 = Quantity(3, factory(NamedUnit.METER))

    # Multiplication with zero
    result1 = q1 * 0
    assert result1.value == 0
    assert result1.unit == q1.unit

    # Multiplication with negative
    result2 = q1 * (-2)
    assert result2.value == -10

    # Multiplication with float
    result3 = q1 * 1.5
    assert result3.value == 7.5

    # Unit combination verification
    result4 = q1 * q2
    assert result4.value == 15
    # The resulting unit should be m*m (square meters)
    assert "m" in result4.unit.numerator
    assert len(result4.unit.numerator) == 2

def test_quantity_division():
    """Test division of Quantities and with numbers."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(2, factory(NamedUnit.SECONDS))
    result = q1 / q2
    assert result.value == 5
    result2 = q1 / 2
    assert result2.value == 5
    with pytest.raises(NotImplementedError):
        q1 / "invalid"  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_division_edge_cases():
    """Test division edge cases and unit combinations."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(2, factory(NamedUnit.SECONDS))

    # Division by float
    result1 = q1 / 2.5
    assert result1.value == 4.0

    # Division by negative
    result2 = q1 / (-2)
    assert result2.value == -5

    # Division resulting in dimensionless quantity
    result3 = q1 / q2
    assert result3.value == 5
    # Units should cancel out
    assert result3.unit.numerator == []
    assert result3.unit.denominator == []

    # Division by zero should raise error (this would be a ZeroDivisionError from Python)
    with pytest.raises(ZeroDivisionError):
        q1 / 0  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_power():
    """Test raising Quantity to a power."""
    q1 = Quantity(2, factory(NamedUnit.SECONDS))
    result = q1 ** 3
    assert result.value == 8
    with pytest.raises(NotImplementedError):
        q1 ** 2.5  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_power_edge_cases():
    """Test power operation edge cases."""
    q1 = Quantity(3, factory(NamedUnit.METER))

    # Power of 0
    result1 = q1 ** 0
    assert result1.value == 1
    # Units to power 0 should result in no units
    assert result1.unit.numerator == []
    assert result1.unit.denominator == []

    # Power of 1
    result2 = q1 ** 1
    assert result2.value == 3
    assert result2.unit == q1.unit

    # Negative base
    q_neg = Quantity(-2, factory(NamedUnit.METER))
    result3 = q_neg ** 2
    assert result3.value == 4

    # Power of 2 for length should give area
    result4 = q1 ** 2
    assert result4.value == 9
    assert len(result4.unit.numerator) == 2  # m*m

def test_quantity_convert():
    """Test converting Quantity to another named unit."""
    q1 = Quantity(120, factory(NamedUnit.SECONDS))
    result = q1.convert(NamedUnit.MINUTES)
    assert result.value == 2
    assert result.unit.named_unit == NamedUnit.MINUTES
    # Test conversion with unnamed unit
    q2 = Quantity(10, factory(""))
    with pytest.raises(ValueError):
        q2.convert(NamedUnit.MINUTES)
    # Test conversion to unnamed unit
    with pytest.raises(NotImplementedError):
        q1.convert("not_a_named_unit")  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement

def test_quantity_convert_edge_cases():
    """Test conversion edge cases and error conditions."""
    # Length conversions
    q_meter = Quantity(1, factory(NamedUnit.METER))
    result1 = q_meter.convert(NamedUnit.CENTIMETER)
    assert result1.value == 100
    assert result1.unit.named_unit == NamedUnit.CENTIMETER

    # Area conversions
    q_area = Quantity(1, factory(NamedUnit.SQUARE_METER))
    result2 = q_area.convert(NamedUnit.SQUARE_CENTIMETER)
    assert result2.value == 10000  # 1 m² = 10,000 cm²

    # Volume conversions
    q_volume = Quantity(1, factory(NamedUnit.CUBIC_METER))
    result3 = q_volume.convert(NamedUnit.LITER)
    assert result3.value == 1000  # 1 m³ = 1,000 L

    # Test conversion with zero value
    q_zero = Quantity(0, factory(NamedUnit.SECONDS))
    result4 = q_zero.convert(NamedUnit.MINUTES)
    assert result4.value == 0

    # Test error for unsupported unit type conversion
    # Create a unit that doesn't have a conversion function
    q_unknown = Quantity(10, factory("unknown"))
    q_unknown.unit._named_unit = None # pylint: disable=protected-access # Force unnamed unit
    with pytest.raises(ValueError, match="Cannot convert quantity with unnamed units"):
        q_unknown.convert(NamedUnit.SECONDS)

def test_quantity_unit_combinations():
    """Test that unit operations produce correct unit combinations."""
    # Length * Length = Area
    q_length1 = Quantity(3, factory(NamedUnit.METER))
    q_length2 = Quantity(4, factory(NamedUnit.METER))
    area_result = q_length1 * q_length2
    assert area_result.value == 12
    # Should detect as square meter
    assert area_result.unit.named_unit == NamedUnit.SQUARE_METER

    # Area * Length = Volume
    q_area = Quantity(5, factory(NamedUnit.SQUARE_METER))
    q_length = Quantity(2, factory(NamedUnit.METER))
    volume_result = q_area * q_length
    assert volume_result.value == 10
    # Should detect as cubic meter
    assert volume_result.unit.named_unit == NamedUnit.CUBIC_METER

    # Volume / Area = Length
    volume_div_result = volume_result / q_area
    assert volume_div_result.value == 2
    assert volume_div_result.unit.named_unit == NamedUnit.METER

def test_multiply_length_produces_area():
    """Multiplying two length quantities yields an area quantity (m * m = m*m)."""
    q1 = Quantity(5, factory(NamedUnit.METER))
    q2 = Quantity(2, factory(NamedUnit.METER))
    result = q1 * q2
    assert result.value == 10
    assert result.unit.named_unit == NamedUnit.SQUARE_METER
    assert result == Quantity(10, factory(NamedUnit.SQUARE_METER))

def test_quantity_dataclass_behavior():
    """Test that Quantity behaves correctly as a dataclass."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))

    # Test field access
    assert q1.value == 10
    assert q1.unit.named_unit == NamedUnit.SECONDS

    # Test immutability (dataclass should allow modification unless frozen)
    q1.value = 15
    assert q1.value == 15

    # Reset for other tests
    q1.value = 10

    # Test that separate instances are independent
    q2.value = 20
    assert q1.value == 10  # Should not affect q1
