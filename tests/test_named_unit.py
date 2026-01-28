"""Unit tests for NamedUnit class methods and properties."""
from units.named_unit import NamedUnit, Category


def test_time_units_classmethod():
    """Test that time_units() returns correct set of time units."""
    time_units = NamedUnit.time_units()
    expected = {NamedUnit.SECONDS, NamedUnit.MINUTES, NamedUnit.HOURS, NamedUnit.DAYS}
    assert time_units == expected
    assert len(time_units) == 4


def test_length_units_classmethod():
    """Test that length_units() returns correct set of length units."""
    length_units = NamedUnit.length_units()
    expected = {
        NamedUnit.MILLIMETER, NamedUnit.CENTIMETER, NamedUnit.METER,
        NamedUnit.KILOMETER, NamedUnit.INCH, NamedUnit.FOOT,
        NamedUnit.YARD, NamedUnit.MILE
    }
    assert length_units == expected
    assert len(length_units) == 8


def test_category_property_time():
    """Test that time units return TIME category."""
    assert NamedUnit.SECONDS.category == Category.TIME
    assert NamedUnit.MINUTES.category == Category.TIME
    assert NamedUnit.HOURS.category == Category.TIME
    assert NamedUnit.DAYS.category == Category.TIME


def test_category_property_length():
    """Test that length units return LENGTH category."""
    assert NamedUnit.METER.category == Category.LENGTH
    assert NamedUnit.KILOMETER.category == Category.LENGTH
    assert NamedUnit.FOOT.category == Category.LENGTH


def test_base_unit_property():
    """Test that base_unit property returns correct base unit for each category."""
    # Time units should have SECONDS as base
    assert NamedUnit.MINUTES.base_unit == NamedUnit.SECONDS
    assert NamedUnit.HOURS.base_unit == NamedUnit.SECONDS

    # Length units should have METER as base
    assert NamedUnit.KILOMETER.base_unit == NamedUnit.METER
    assert NamedUnit.FOOT.base_unit == NamedUnit.METER

    # Base units should return themselves
    assert NamedUnit.SECONDS.base_unit == NamedUnit.SECONDS
    assert NamedUnit.METER.base_unit == NamedUnit.METER


def test_each_unit_in_exactly_one_category():
    """Test that each NamedUnit member belongs to exactly one category."""
    # Get all category sets
    time_units = NamedUnit.time_units()
    length_units = NamedUnit.length_units()
    area_units = NamedUnit.area_units()
    volume_units = NamedUnit.volume_units()

    # Get all NamedUnit members
    all_named_units = set(NamedUnit)

    # Verify categories don't overlap
    assert time_units.isdisjoint(length_units), "TIME and LENGTH categories overlap"
    assert time_units.isdisjoint(area_units), "TIME and AREA categories overlap"
    assert time_units.isdisjoint(volume_units), "TIME and VOLUME categories overlap"
    assert length_units.isdisjoint(area_units), "LENGTH and AREA categories overlap"
    assert length_units.isdisjoint(volume_units), "LENGTH and VOLUME categories overlap"
    assert area_units.isdisjoint(volume_units), "AREA and VOLUME categories overlap"

    # Verify all units are categorized
    categorized_units = time_units | length_units | area_units | volume_units
    assert categorized_units == all_named_units, \
        f"Missing units: {all_named_units - categorized_units}, " \
        f"Extra units: {categorized_units - all_named_units}"

    # Verify each unit appears in exactly one category
    for unit in all_named_units:
        categories_count = sum([
            unit in time_units,
            unit in length_units,
            unit in area_units,
            unit in volume_units
        ])
        assert categories_count == 1, \
            f"{unit} appears in {categories_count} categories (expected 1)"
