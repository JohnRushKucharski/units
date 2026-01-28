#!/usr/bin/env python3
"""
Units Package API Examples
==========================

This script demonstrates the units package API.
"""

import sys
sys.path.insert(0, 'src')

# Import the main API components
from units import Quantity, NamedUnit, unit, quantity, convert # pylint: disable=wrong-import-position

def main():
    '''
    Demonstrate the units package API with examples.
    '''
    print("Units Package API Examples")
    print("=" * 50)

    # 1. Creating Units
    print("\n1. Creating Units")
    print("-" * 20)

    # Method 1: From string abbreviations
    speed_unit = unit('m/s')
    area_unit = unit('m*m')
    acceleration_unit = unit('m/s*s')
    print(f"Speed unit from string: {speed_unit.unit_string}")
    print(f"Area unit from string: {area_unit.unit_string}")
    print(f"Acceleration unit: {acceleration_unit.unit_string}")

    # Method 2: From NamedUnit enum
    length_unit = unit(NamedUnit.METER)
    time_unit = unit(NamedUnit.SECONDS)
    print(f"Length unit from NamedUnit: {length_unit.unit_string}")
    print(f"Time unit from NamedUnit: {time_unit.unit_string}")

    # 2. Creating Quantities
    print("\n2. Creating Quantities")
    print("-" * 20)

    # Method 1: Using quantity() factory function
    distance = quantity(100, NamedUnit.METER)
    time_elapsed = quantity(10, 's')

    print(f"Distance: {distance}")
    print(f"Time: {time_elapsed}")

    # Method 2: Direct Quantity constructor
    force = Quantity(500, unit('kg*m/s*s'))
    print(f"Force: {force}")

    # Method 3: Using custom units for mass (since KILOGRAM isn't in NamedUnit)
    mass = quantity(70, 'kg')
    print(f"Mass: {mass}")

    # 3. Unit Arithmetic
    print("\n3. Unit Arithmetic")
    print("-" * 20)

    # Calculate speed from distance/time
    speed = distance / time_elapsed
    print(f"Speed = Distance / Time = {speed}")

    # Calculate kinetic energy: KE = 0.5 * m * v²
    velocity = quantity(10, 'm/s')
    half = quantity(0.5, '')  # dimensionless constant
    kinetic_energy = half * mass * (velocity ** 2)
    print(f"Kinetic Energy = 0.5 * {mass} * ({velocity})² = {kinetic_energy}")

    # 4. Unit Conversions
    print("\n4. Unit Conversions")
    print("-" * 20)

    # Method 1: Using convert() function
    meters_value = 5.0
    feet_value = convert(meters_value, NamedUnit.METER, NamedUnit.FOOT)
    print(f"{meters_value} meters = {feet_value:.2f} feet")

    # Convert with strings
    miles_value = convert(1, 'km', 'mi')
    print(f"1 kilometer = {miles_value:.4f} miles")

    # Method 2: Using Quantity.convert()
    distance_m = quantity(100, NamedUnit.METER)
    distance_ft = distance_m.convert(NamedUnit.FOOT)
    print(f"{distance_m} = {distance_ft}")

    # 5. Working with Different Unit Types
    print("\n5. Working with Different Unit Types")
    print("-" * 20)

    # Time conversions
    hours = convert(120, NamedUnit.MINUTES, NamedUnit.HOURS)
    print(f"120 minutes = {hours} hours")

    # Area conversions
    area_sqft = convert(1, NamedUnit.SQUARE_METER, NamedUnit.SQUARE_FOOT)
    print(f"1 square meter = {area_sqft:.2f} square feet")

    # Volume conversions
    liters = convert(1, NamedUnit.CUBIC_METER, NamedUnit.LITER)
    print(f"1 cubic meter = {liters} liters")

    # 6. Custom Base Values (value_base)
    print("\n6. Custom Base Values (value_base)")
    print("-" * 20)

    # Express large values in thousands, millions, etc.
    population = Quantity(250, unit('people'), value_base=1000)  # 250k people
    print(f"Population: {population.value} (in thousands) = {population.normal_value} people")
    
    revenue = Quantity(5.2, unit('USD'), value_base=1_000_000)  # 5.2M USD
    print(f"Revenue: ${revenue.value}M = ${revenue.normal_value:,.0f}")
    
    # Arithmetic preserves value_base when units don't change
    new_population = population + Quantity(50, unit('people'), value_base=1000)  # +50k
    print(f"New population: {new_population.value}k people")

    # 7. Available Named Units
    print("\n7. Available Named Units")
    print("-" * 20)

    from units.named_unit import Category
    print("Time units:", [u for u in NamedUnit if u.category == Category.TIME])
    print("Length units:", [u for u in NamedUnit if u.category == Category.LENGTH][:5], "...")
    print("Area units:", [u for u in NamedUnit if u.category == Category.AREA][:5], "...")
    print("Volume units:", [u for u in NamedUnit if u.category == Category.VOLUME][:5], "...")

    # 8. Error Handling Examples
    print("\n8. Error Handling")
    print("-" * 20)

    try:
        # This will fail - can't add different units
        _ = distance + time_elapsed  # This will raise ValueError
    except ValueError as e:
        print(f"[X] Adding incompatible units: {e}")

    try:
        # This will fail - invalid unit conversion
        _ = convert(5, NamedUnit.METER, NamedUnit.SECONDS)  # This will raise ValueError
    except ValueError as e:
        print(f"[X] Invalid conversion: {e}")

    print("\n[OK] API Examples Complete!")

if __name__ == "__main__":
    main()
