# """Unit tests for categories.py module."""
# from units.categories import Category, TIME_UNITS, UNIT_CATEGORIES, CONVERSION_FUNCTIONS
# from units.named_unit import NamedUnit


# def test_time_units_contents():
#     """Test TIME_UNITS contains all expected NamedUnit values."""
#     expected = {NamedUnit.SECONDS, NamedUnit.MINUTES, NamedUnit.HOURS, NamedUnit.DAYS}
#     assert TIME_UNITS == expected

# def test_unit_categories_time():
#     """Test UNIT_CATEGORIES['TIME'] is TIME_UNITS."""
#     assert Category.TIME in UNIT_CATEGORIES
#     assert UNIT_CATEGORIES[Category.TIME] == TIME_UNITS

# def test_conversion_functions_time():
#     """Test CONVERSION_FUNCTIONS['TIME'] is callable and matches time.convert signature."""
#     assert Category.TIME in CONVERSION_FUNCTIONS
#     assert callable(CONVERSION_FUNCTIONS[Category.TIME])

#     # Check that the function can convert seconds to minutes
#     result = CONVERSION_FUNCTIONS[Category.TIME](120, NamedUnit.SECONDS, NamedUnit.MINUTES)
#     assert result == 2

#     # Check that the function can convert minutes to seconds
#     result = CONVERSION_FUNCTIONS[Category.TIME](2, NamedUnit.MINUTES, NamedUnit.SECONDS)
#     assert result == 120

# def test_category_subset():
#     """Test that TIME_UNITS is a subset of UNIT_CATEGORIES['TIME']."""
#     assert NamedUnit.SECONDS in Category.TIME.value
