#!/usr/bin/env python3
"""Simple test to verify the units package imports and runs correctly."""

import sys
sys.path.insert(0, 'src')

try:
    from units import unit, quantity, convert, NamedUnit
    print("✓ All imports successful")

    # Test basic functionality
    unit_m = unit(NamedUnit.METER)
    test_quantity = quantity(5.0, unit_m)
    print(f"✓ Created quantity: {test_quantity}")

    # Test conversion
    converted = test_quantity.convert(NamedUnit.FOOT)
    print(f"✓ Converted 5 meters to feet: {converted}")

    # Test convert function
    converted_value = convert(5.0, NamedUnit.METER, NamedUnit.FOOT)
    print(f"✓ Convert function: 5 meters = {converted_value:.2f} feet")

    print("\n✓ Units package is working correctly!")

except Exception as e:  # pylint: disable=broad-except
    print(f"✗ Error: {e}")
    sys.exit(1)
