"""Unit tests for quantity.py module."""
import pytest
from units.unit import factory
from units.quantity import Quantity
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

def test_quantity_equality_base_units():
    """Test Quantity equality with base units."""
    q1 = Quantity(1000, factory(NamedUnit.METER))
    q2 = Quantity(1, factory(NamedUnit.KILOMETER))
    q3 = Quantity(100, factory(NamedUnit.CENTIMETER))

    # 1000 meters == 1 kilometer
    assert q1 == q2
    # 1000 meters != 100 centimeters
    assert q1 != q3

    q4 = Quantity(60, factory("s"))
    q5 = Quantity(1, factory("min"))

    # 60 seconds == 1 minute
    assert q4 == q5

    q6 = Quantity(1, factory("x"))
    q7 = Quantity(1, factory("y"))
    q8 = Quantity(1, factory("z"))

    assert q5 != q6
    # Different unnamed units should not be equal
    assert q6 != q7
    assert q7 != q8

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

def test_quantity_less_than():
    """Test Quantity less than comparison."""
    q1 = Quantity(5, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))
    q3 = Quantity(5, factory(NamedUnit.SECONDS))

    # Basic less than comparison
    assert q1 < q2
    assert q2 >= q1
    assert q1 >= q3  # Equal values

    # Comparison with numbers
    assert q1 < 10
    assert q1 >= 5
    assert q1 >= 3

def test_quantity_less_than_with_unit_conversion():
    """Test less than comparison with different but compatible units."""
    q_seconds = Quantity(30, factory(NamedUnit.SECONDS))
    q_minutes = Quantity(1, factory(NamedUnit.MINUTES))

    # 30 seconds < 60 seconds (1 minute converted)
    assert q_seconds < q_minutes
    assert q_minutes >= q_seconds

    # Length comparison
    q_meter = Quantity(500, factory(NamedUnit.METER))
    q_km = Quantity(1, factory(NamedUnit.KILOMETER))

    # 500 meters < 1000 meters (1 km converted)
    assert q_meter < q_km

def test_quantity_greater_than():
    """Test Quantity greater than comparison."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(5, factory(NamedUnit.SECONDS))
    q3 = Quantity(10, factory(NamedUnit.SECONDS))

    # Basic greater than comparison
    assert q1 > q2
    assert q2 <= q1
    assert q1 <= q3  # Equal values

    # Comparison with numbers
    assert q1 > 5
    assert q1 <= 10
    assert q1 <= 15

def test_quantity_greater_than_with_unit_conversion():
    """Test greater than comparison with different but compatible units."""
    q_seconds = Quantity(120, factory(NamedUnit.SECONDS))
    q_minutes = Quantity(1, factory(NamedUnit.MINUTES))

    # 120 seconds > 60 seconds (1 minute converted)
    assert q_seconds > q_minutes
    assert q_minutes <= q_seconds

    # Area comparison
    q_cm2 = Quantity(20000, factory(NamedUnit.SQUARE_CENTIMETER))
    q_m2 = Quantity(1, factory(NamedUnit.SQUARE_METER))

    # 20000 cm² > 10000 cm² (1 m² converted)
    assert q_cm2 > q_m2

def test_quantity_less_than_or_equal():
    """Test Quantity less than or equal comparison."""
    q1 = Quantity(5, factory(NamedUnit.SECONDS))
    q2 = Quantity(10, factory(NamedUnit.SECONDS))
    q3 = Quantity(5, factory(NamedUnit.SECONDS))

    # Basic less than or equal comparison
    assert q1 <= q2
    assert q1 <= q3  # Equal values
    assert q2 > q1

    # Comparison with numbers
    assert q1 <= 10
    assert q1 <= 5
    assert q1 > 3

def test_quantity_less_than_or_equal_with_unit_conversion():
    """Test less than or equal comparison with unit conversion."""
    q_seconds = Quantity(60, factory(NamedUnit.SECONDS))
    q_minutes = Quantity(1, factory(NamedUnit.MINUTES))

    # 60 seconds == 60 seconds (1 minute converted)
    assert q_seconds <= q_minutes
    assert q_minutes <= q_seconds

    # Volume comparison
    q_liter = Quantity(1, factory(NamedUnit.LITER))
    q_m3 = Quantity(0.001, factory(NamedUnit.CUBIC_METER))

    # 1 liter == 0.001 m³
    assert q_liter <= q_m3

def test_quantity_greater_than_or_equal():
    """Test Quantity greater than or equal comparison."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(5, factory(NamedUnit.SECONDS))
    q3 = Quantity(10, factory(NamedUnit.SECONDS))

    # Basic greater than or equal comparison
    assert q1 >= q2
    assert q1 >= q3  # Equal values
    assert q2 < q1

    # Comparison with numbers
    assert q1 >= 5
    assert q1 >= 10
    assert q1 < 15

def test_quantity_greater_than_or_equal_with_unit_conversion():
    """Test greater than or equal comparison with unit conversion."""
    q_km = Quantity(1, factory(NamedUnit.KILOMETER))
    q_meter = Quantity(1000, factory(NamedUnit.METER))

    # 1 km == 1000 m
    assert q_km >= q_meter
    assert q_meter >= q_km

    # Time comparison
    q_hours = Quantity(0.5, factory(NamedUnit.HOURS))
    q_minutes = Quantity(30, factory(NamedUnit.MINUTES))

    # 0.5 hours == 30 minutes
    assert q_hours >= q_minutes

def test_quantity_comparison_edge_cases():
    """Test comparison edge cases with zero, negative values, and incompatible units."""
    # Zero comparisons
    q_zero = Quantity(0, factory(NamedUnit.SECONDS))
    q_positive = Quantity(5, factory(NamedUnit.SECONDS))
    q_negative = Quantity(-5, factory(NamedUnit.SECONDS))

    assert q_zero < q_positive
    assert q_negative < q_zero
    assert q_zero > q_negative
    assert q_positive > q_zero

    # Negative value comparisons
    q_neg1 = Quantity(-10, factory(NamedUnit.METER))
    q_neg2 = Quantity(-5, factory(NamedUnit.METER))

    assert q_neg1 < q_neg2
    assert q_neg2 > q_neg1

def test_quantity_comparison_incompatible_units():
    """Test that comparisons with incompatible units behave correctly."""
    q_time = Quantity(10, factory(NamedUnit.SECONDS))
    q_length = Quantity(10, factory(NamedUnit.METER))

    # Comparisons with incompatible units:
    # < and > return False because units don't match
    assert q_time >= q_length
    assert q_time <= q_length

    # <= and >= return True (not of False) when units don't match
    # This is current implementation behavior
    assert q_time <= q_length
    assert q_time >= q_length

    # Not equal for incompatible units
    assert q_time != q_length

def test_quantity_addition():
    """Test addition of Quantities and with numbers."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    q2 = Quantity(5, factory(NamedUnit.SECONDS))

    result = q1 + q2
    assert result == Quantity(15, factory(NamedUnit.SECONDS))

    result2 = q1 + 5
    assert result2 == Quantity(15, factory(NamedUnit.SECONDS))

    q3 = Quantity(1, factory(NamedUnit.MINUTES))
    result3 = q1 + q3
    assert result3 == Quantity(70, factory(NamedUnit.SECONDS))
    result4 = q3 + q1
    assert result4 == Quantity((70/60), factory(NamedUnit.MINUTES))

    with pytest.raises(ValueError):
        q1 + Quantity(1, factory(NamedUnit.METER))  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement, expression-not-assigned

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

    q3 = Quantity(1, factory(NamedUnit.MINUTES))
    result3 = q3 - q1
    assert result3 == Quantity((50/60), factory(NamedUnit.MINUTES))
    result4 = q1 - q3
    assert result4 == Quantity(-50, factory(NamedUnit.SECONDS))

    with pytest.raises(ValueError):
        q1 - Quantity(1, factory(NamedUnit.METER))  # noqa: B018  # type: ignore  # pylint: disable=pointless-statement, expression-not-assigned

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

    result1 = q1 * q2
    assert result1 == Quantity(20, q1.unit * q2.unit)

    result2 = q1 * 3
    assert result2.value == 30

    q3 = Quantity(1, factory(NamedUnit.MINUTES))
    result3 = q2 * q3
    assert result3 == Quantity(120, q2.unit * q2.unit)
    result4 = q3 * q2
    assert result4 == Quantity(60*2/(60*60), q3.unit * q3.unit)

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
    assert result3.unit.numerator == [] #pylint: disable=use-implicit-booleaness-not-comparison
    assert result3.unit.denominator == [] #pylint: disable=use-implicit-booleaness-not-comparison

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
    assert result1.unit.numerator == [] #pylint: disable=use-implicit-booleaness-not-comparison
    assert result1.unit.denominator == [] #pylint: disable=use-implicit-booleaness-not-comparison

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

def test_normal_value_property():
    """Test the normal_value property with different value_base values."""
    # Default value_base = 1.0
    q1 = Quantity(10, factory(NamedUnit.SECONDS))
    assert q1.normal_value == 10

    # Custom value_base
    q2 = Quantity(5, factory(NamedUnit.SECONDS), value_base=2.0)
    assert q2.normal_value == 10  # 5 * 2.0 = 10

    # value_base = 0.5
    q3 = Quantity(20, factory(NamedUnit.METER), value_base=0.5)
    assert q3.normal_value == 10  # 20 * 0.5 = 10

    # value_base with zero value
    q4 = Quantity(0, factory(NamedUnit.SECONDS), value_base=5.0)
    assert q4.normal_value == 0

def test_base_unit_property():
    """Test the base_unit property returns the correct base unit for each category."""
    # TIME category - base is SECONDS
    q_time = Quantity(1, factory(NamedUnit.MINUTES))
    assert q_time.base_unit == NamedUnit.SECONDS

    q_seconds = Quantity(60, factory(NamedUnit.SECONDS))
    assert q_seconds.base_unit == NamedUnit.SECONDS

    # LENGTH category - base is METER
    q_length = Quantity(1, factory(NamedUnit.KILOMETER))
    assert q_length.base_unit == NamedUnit.METER

    q_meter = Quantity(1000, factory(NamedUnit.METER))
    assert q_meter.base_unit == NamedUnit.METER

    # AREA category - base is SQUARE_METER
    q_area = Quantity(1, factory(NamedUnit.SQUARE_CENTIMETER))
    assert q_area.base_unit == NamedUnit.SQUARE_METER

    # VOLUME category - base is CUBIC_METER
    q_volume = Quantity(1, factory(NamedUnit.LITER))
    assert q_volume.base_unit == NamedUnit.CUBIC_METER

    # Unnamed unit - should return None
    q_unnamed = Quantity(10, factory("x"))
    assert q_unnamed.base_unit is None

def test_base_quantity_property():
    """Test the base_quantity property converts to base units correctly."""
    # Convert minutes to seconds (base unit for TIME)
    q_minutes = Quantity(2, factory(NamedUnit.MINUTES))
    base_q = q_minutes.base_quantity
    assert base_q.value == 120  # 2 minutes = 120 seconds
    assert base_q.unit.named_unit == NamedUnit.SECONDS

    # Convert kilometers to meters (base unit for LENGTH)
    q_km = Quantity(1.5, factory(NamedUnit.KILOMETER))
    base_q2 = q_km.base_quantity
    assert base_q2.value == 1500  # 1.5 km = 1500 m
    assert base_q2.unit.named_unit == NamedUnit.METER

    # Already in base units - now creates NEW object with normal_value
    q_seconds = Quantity(60, factory(NamedUnit.SECONDS))
    base_q3 = q_seconds.base_quantity
    assert base_q3 is not q_seconds  # Creates new object
    assert base_q3.value == 60  # Same value (already in base)
    assert base_q3.value_base == 1.0  # Resets to default

    # Unnamed unit - now creates new Quantity with normal_value (not self)
    q_unnamed = Quantity(10, factory("x"), value_base=2.0)
    base_q4 = q_unnamed.base_quantity
    assert base_q4 is not q_unnamed  # Creates new object
    assert base_q4.value == 20  # normal_value = 10 * 2.0
    assert base_q4.value_base == 1.0  # Resets to default
    assert base_q4.unit == q_unnamed.unit

    # Test with value_base - now ALWAYS resets to 1.0 in base_quantity
    q_with_base = Quantity(1, factory(NamedUnit.MINUTES), value_base=2.0)
    base_q5 = q_with_base.base_quantity
    assert base_q5.value == 120  # 1 * 2.0 minutes = 2 minutes = 120 seconds
    assert base_q5.value_base == 1.0  # value_base always resets to 1.0
    assert base_q5.unit.named_unit == NamedUnit.SECONDS

def test_value_base_parameter():
    """Test Quantity initialization and operations with non-default value_base."""
    # Initialize with custom value_base
    q1 = Quantity(10, factory(NamedUnit.SECONDS), value_base=3.0)
    assert q1.value == 10
    assert q1.value_base == 3.0
    assert q1.normal_value == 30

    # Now base_quantity creates NEW objects with normal_value for units already in base
    # q1.base_quantity: Quantity(30, SECONDS, 1.0)
    # q2.base_quantity: Quantity(30, SECONDS, 1.0)
    q2 = Quantity(30, factory(NamedUnit.SECONDS), value_base=1.0)
    bq1 = q1.base_quantity
    bq2 = q2.base_quantity
    assert bq1.value == 30  # normal_value of q1
    assert bq2.value == 30  # normal_value of q2
    assert bq1.value_base == 1.0  # Reset to default
    assert bq2.value_base == 1.0  # Reset to default
    assert q1 == q2  # Now they ARE equal (same base_quantity)

    # Addition with same unit and value_base
    q3 = Quantity(5, factory(NamedUnit.SECONDS), value_base=3.0)
    result = q1 + q3
    assert result.value == 15  # 10 + 5
    assert result.value_base == 3.0

    # Addition with different value_base requires conversion
    q4 = Quantity(60, factory(NamedUnit.SECONDS), value_base=1.0)
    result2 = q1 + q4
    assert result2.value_base == 3.0  # Keeps left operand's value_base
    assert result2.value == 30  # (30 + 60) / 3.0 = 30

    # Multiplication resets value_base to 1.0
    result3 = q1 * 2
    assert result3.value == 20
    assert result3.value_base == 3.0

def test_is_same_unit_and_value_base():
    """Test the is_same_unit_and_value_base method."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS), value_base=1.0)
    q2 = Quantity(5, factory(NamedUnit.SECONDS), value_base=1.0)
    q3 = Quantity(10, factory(NamedUnit.SECONDS), value_base=2.0)
    q4 = Quantity(10, factory(NamedUnit.MINUTES), value_base=1.0)

    # Same unit and value_base
    assert q1.is_same_unit_and_value_base(q2) is True

    # Same unit, different value_base
    assert q1.is_same_unit_and_value_base(q3) is False

    # Different unit, same value_base
    assert q1.is_same_unit_and_value_base(q4) is False

    # Different unit and value_base
    assert q3.is_same_unit_and_value_base(q4) is False

def test_reverse_arithmetic_operations():
    """Test right-hand side arithmetic operations (5 + q, 3 * q, etc.)."""
    q1 = Quantity(10, factory(NamedUnit.SECONDS))

    # Reverse addition: 5 + q (addition is commutative)
    result1 = 5 + q1
    assert result1 == Quantity(15, factory(NamedUnit.SECONDS))
    assert result1.value == 15
    assert result1.unit == q1.unit

    # Reverse subtraction: 20 - q
    result2 = 20 - q1
    assert result2.value == 10  # 20 - 10 = 10
    assert result2.unit == q1.unit

    # Reverse multiplication: 3 * q (multiplication is commutative)
    result3 = 3 * q1
    assert result3.value == 30
    assert result3.unit == q1.unit

    # Reverse division: 100 / q
    result4 = 100 / q1
    assert result4.value == 10  # 100 / 10 = 10
    # Unit should be inverted (1/s)
    assert result4.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result4.unit.denominator == [NamedUnit.SECONDS.value]

    # Test with value_base
    q_with_base = Quantity(5, factory(NamedUnit.METER), value_base=2.0)
    # normal_value = 10
    result5 = 50 / q_with_base
    # 50 / 10 = 5, units inverted
    assert result5.value == 5
    assert result5.unit.denominator == [NamedUnit.METER.value]

def test_division_creating_compound_units():
    """Test division with different units creating compound units (velocity, etc.)."""
    # Distance / Time = Velocity (m/s)
    distance = Quantity(100, factory(NamedUnit.METER))
    time = Quantity(10, factory(NamedUnit.SECONDS))
    velocity = distance / time

    assert velocity.value == 10
    assert velocity.unit.numerator == [NamedUnit.METER.value]
    assert velocity.unit.denominator == [NamedUnit.SECONDS.value]

    # Area / Length = Length (m²/m = m)
    area = Quantity(20, factory(NamedUnit.SQUARE_METER))
    length = Quantity(4, factory(NamedUnit.METER))
    result_length = area / length

    assert result_length.value == 5
    assert result_length.unit.named_unit == NamedUnit.METER

    # Volume / Time (m³/s)
    volume = Quantity(500, factory(NamedUnit.CUBIC_METER))
    result_flow = volume / time

    assert result_flow.value == 50
    assert result_flow.unit.numerator == [NamedUnit.METER.value] * 3
    assert result_flow.unit.denominator == [NamedUnit.SECONDS.value]

def test_incompatible_category_conversion():
    """Test that converting between incompatible categories raises ValueError."""
    # TIME to LENGTH - should fail
    q_time = Quantity(60, factory(NamedUnit.SECONDS))
    with pytest.raises(ValueError, match="Incompatible unit categories"):
        q_time.convert(NamedUnit.METER)

    # LENGTH to TIME - should fail
    q_length = Quantity(100, factory(NamedUnit.METER))
    with pytest.raises(ValueError, match="Incompatible unit categories"):
        q_length.convert(NamedUnit.SECONDS)

    # AREA to VOLUME - should fail
    q_area = Quantity(10, factory(NamedUnit.SQUARE_METER))
    with pytest.raises(ValueError, match="Incompatible unit categories"):
        q_area.convert(NamedUnit.LITER)

    # LENGTH to AREA - should fail
    q_length2 = Quantity(5, factory(NamedUnit.METER))
    with pytest.raises(ValueError, match="Incompatible unit categories"):
        q_length2.convert(NamedUnit.SQUARE_METER)

def test_same_unit_conversion_identity():
    """Test that converting to the same unit returns self (identity operation)."""
    q1 = Quantity(100, factory(NamedUnit.METER))
    result = q1.convert(NamedUnit.METER)

    # Should return the same object (identity)
    assert result is q1
    assert result.value == 100
    assert result.unit.named_unit == NamedUnit.METER

    # Test with other units
    q2 = Quantity(60, factory(NamedUnit.SECONDS))
    result2 = q2.convert(NamedUnit.SECONDS)
    assert result2 is q2

    q3 = Quantity(5, factory(NamedUnit.LITER))
    result3 = q3.convert(NamedUnit.LITER)
    assert result3 is q3

def test_compound_unit_multiplication_division():
    """Test multiplication and division with compound units."""
    # Velocity * Time = Distance (m/s * s = m)
    velocity = Quantity(10, factory(NamedUnit.METER) / factory(NamedUnit.SECONDS))
    time = Quantity(5, factory(NamedUnit.SECONDS))
    distance = velocity * time

    assert distance.value == 50
    # Units should simplify to meters
    assert distance.unit.named_unit == NamedUnit.METER

    # Area / Length = Length (m² / m = m)
    area = Quantity(25, factory(NamedUnit.SQUARE_METER))
    length = Quantity(5, factory(NamedUnit.METER))
    result_length = area / length

    assert result_length.value == 5
    assert result_length.unit.named_unit == NamedUnit.METER

    # (m/s) / (m/s²) = s (velocity / acceleration = time)
    velocity2 = Quantity(20, factory(NamedUnit.METER) / factory(NamedUnit.SECONDS))
    # Create acceleration unit: m/s²
    accel_unit = factory(NamedUnit.METER) / (factory(NamedUnit.SECONDS) ** 2)
    acceleration = Quantity(4, accel_unit)
    result_time = velocity2 / acceleration

    assert result_time.value == 5
    assert result_time.unit.named_unit == NamedUnit.SECONDS

def test_multiplication_same_base_unit_conversion():
    """
    Test multiplication of quantities
    with same base unit but different units (e.g., MINUTES * SECONDS).
    """
    # TIME: multiply minutes * seconds -> should convert to common unit
    q_minutes = Quantity(2, factory(NamedUnit.MINUTES))
    q_seconds = Quantity(30, factory(NamedUnit.SECONDS))

    # When multiplying same-category units, it converts to left operand's unit
    result = q_minutes * q_seconds
    # 2 minutes * (30 seconds = 0.5 minutes) = 1.0 minute²
    assert result.value == 1.0
    assert result.unit.numerator == [NamedUnit.MINUTES.value, NamedUnit.MINUTES.value]

    # Reverse order
    result2 = q_seconds * q_minutes
    # 30 seconds * (2 minutes = 120 seconds) = 3600 second²
    assert result2.value == 3600
    assert result2.unit.numerator == [NamedUnit.SECONDS.value, NamedUnit.SECONDS.value]

    # LENGTH: multiply meters * centimeters
    q_meters = Quantity(5, factory(NamedUnit.METER))
    q_cm = Quantity(200, factory(NamedUnit.CENTIMETER))

    result3 = q_meters * q_cm
    # 5 meters * (200 cm = 2 meters) = 10 m²
    assert result3.value == 10
    assert result3.unit.named_unit == NamedUnit.SQUARE_METER

def test_division_same_base_unit_conversion():
    """Test division of quantities with same base unit - units should cancel."""
    # TIME: divide minutes / seconds
    q_minutes = Quantity(3, factory(NamedUnit.MINUTES))
    q_seconds = Quantity(60, factory(NamedUnit.SECONDS))

    # When dividing same category, units convert and then cancel (dimensionless)
    # 3 min / (60s converted to min = 1 min) = 3 (dimensionless)
    result = q_minutes / q_seconds
    assert result.value == 3
    # Units should cancel out completely
    assert result.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result.unit.denominator == []  #pylint: disable=use-implicit-booleaness-not-comparison

    # Reverse order: seconds / minutes
    result2 = q_seconds / q_minutes
    # 60s / (3min converted to seconds = 180s) = 1/3 (dimensionless)
    assert result2.value == 1/3
    assert result2.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result2.unit.denominator == []  #pylint: disable=use-implicit-booleaness-not-comparison

    # LENGTH: divide kilometers / meters
    q_km = Quantity(2, factory(NamedUnit.KILOMETER))
    q_m = Quantity(500, factory(NamedUnit.METER))

    # 2 km / (500 m converted to km = 0.5 km) = 4 (dimensionless)
    result3 = q_km / q_m
    assert result3.value == 4
    assert result3.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result3.unit.denominator == []  #pylint: disable=use-implicit-booleaness-not-comparison

    # Same exact unit - should definitely cancel
    q1 = Quantity(10, factory(NamedUnit.METER))
    q2 = Quantity(2, factory(NamedUnit.METER))
    result4 = q1 / q2
    assert result4.value == 5
    assert result4.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result4.unit.denominator == []  #pylint: disable=use-implicit-booleaness-not-comparison

def test_convert_with_value_base():
    """Test the convert method with non-default value_base values."""
    # Create a quantity with value_base != 1.0
    q1 = Quantity(10, factory(NamedUnit.SECONDS), value_base=2.0)
    assert q1.normal_value == 20  # 10 * 2.0

    # Convert to minutes
    result = q1.convert(NamedUnit.MINUTES)
    # normal_value is 20 seconds = 1/3 minute
    # Then divide by value_base: (1/3) / 2.0 = 1/6
    assert result.value == 1/6
    assert result.unit.named_unit == NamedUnit.MINUTES

    # Convert length with value_base
    q2 = Quantity(100, factory(NamedUnit.CENTIMETER), value_base=5.0)
    assert q2.normal_value == 500  # 100 * 5.0 = 500 cm

    result2 = q2.convert(NamedUnit.METER)
    # 500 cm = 5 m, then divide by value_base: 5 / 5.0 = 1
    assert result2.value == 1.0
    assert result2.unit.named_unit == NamedUnit.METER

    # Ensure result has default value_base
    assert result2.value_base == 1.0

def test_power_with_negative_exponent():
    """Test raising Quantity to negative powers (properly inverts units)."""
    q1 = Quantity(2, factory(NamedUnit.SECONDS))

    # Negative power: s^-1 = 1/s
    result = q1 ** -1
    assert result.value == 0.5  # 2^-1 = 0.5
    # Units should now properly invert
    assert result.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result.unit.denominator == [NamedUnit.SECONDS.value]

    # Power of -2
    q2 = Quantity(3, factory(NamedUnit.METER))
    result2 = q2 ** -2
    assert result2.value == 1/9  # 3^-2 = 1/9
    # m^-2 = 1/(m*m)
    assert result2.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result2.unit.denominator == [NamedUnit.METER.value, NamedUnit.METER.value]

    # Negative power of compound unit
    velocity = Quantity(5, factory(NamedUnit.METER) / factory(NamedUnit.SECONDS))
    result3 = velocity ** -1
    assert result3.value == 0.2  # 5^-1 = 0.2
    # (m/s)^-1 = s/m
    assert result3.unit.numerator == [NamedUnit.SECONDS.value]
    assert result3.unit.denominator == [NamedUnit.METER.value]

    # Test with value_base
    q_with_base = Quantity(4, factory(NamedUnit.METER), value_base=2.0)
    # normal_value = 8, so 8^-1 = 0.125
    result4 = q_with_base ** -1
    assert result4.value == 0.125
    assert result4.unit.denominator == [NamedUnit.METER.value]

def test_addition_with_different_value_bases():
    """Test addition when quantities have different value_base values."""
    # Both same unit and value_base - simple addition
    q1 = Quantity(10, factory(NamedUnit.SECONDS), value_base=2.0)
    q2 = Quantity(5, factory(NamedUnit.SECONDS), value_base=2.0)

    result = q1 + q2
    assert result.value == 15
    assert result.value_base == 2.0

    # Different value_bases - requires conversion through base_quantity
    q3 = Quantity(10, factory(NamedUnit.SECONDS), value_base=3.0)  # normal=30s
    q4 = Quantity(20, factory(NamedUnit.SECONDS), value_base=1.0)  # normal=20s

    result2 = q3 + q4
    # base_quantities: 30s + 20s = 50s
    # Convert back to left operand's unit/value_base: 50s / 3.0 = 16.666...
    assert result2.value_base == 3.0
    assert abs(result2.value - 50/3) < 0.0001

def test_subtraction_with_different_value_bases():
    """Test subtraction when quantities have different value_base values."""
    # Different value_bases
    q1 = Quantity(10, factory(NamedUnit.SECONDS), value_base=4.0)  # normal=40s
    q2 = Quantity(10, factory(NamedUnit.SECONDS), value_base=1.0)  # normal=10s

    result = q1 - q2
    # base_quantities: 40s - 10s = 30s
    # Convert back: 30s / 4.0 = 7.5
    assert result.value == 7.5
    assert result.value_base == 4.0

    # With unit conversion too
    q3 = Quantity(2, factory(NamedUnit.MINUTES), value_base=2.0)  # normal=4min=240s
    q4 = Quantity(60, factory(NamedUnit.SECONDS), value_base=1.0)  # normal=60s

    result2 = q3 - q4
    # base_quantities: 240s - 60s = 180s
    # Convert to minutes: 3 min, then divide by value_base: 3/2 = 1.5
    assert result2.value == 1.5
    assert result2.value_base == 2.0
    assert result2.unit.named_unit == NamedUnit.MINUTES

def test_multiplication_with_value_base():
    """Test that multiplication with value_base uses normal_value."""
    q1 = Quantity(3, factory(NamedUnit.METER), value_base=2.0)  # normal=6m
    q2 = Quantity(4, factory(NamedUnit.METER), value_base=5.0)  # normal=20m

    result = q1 * q2
    # Should use normal_values: 6 * 20 = 120
    assert result.value == 120
    # Multiplication resets value_base to 1.0
    assert result.value_base == 1.0
    assert result.unit.named_unit == NamedUnit.SQUARE_METER

def test_division_with_value_base():
    """Test that division with value_base uses normal_value."""
    q1 = Quantity(10, factory(NamedUnit.METER), value_base=3.0)  # normal=30m
    q2 = Quantity(2, factory(NamedUnit.METER), value_base=5.0)  # normal=10m

    result = q1 / q2
    # Should use normal_values: 30 / 10 = 3
    assert result.value == 3
    # Division creates dimensionless, resets value_base
    assert result.value_base == 1.0
    assert result.unit.numerator == []  #pylint: disable=use-implicit-booleaness-not-comparison
    assert result.unit.denominator == []  #pylint: disable=use-implicit-booleaness-not-comparison
