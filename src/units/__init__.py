"""
Units Package - simple, intuitive units and unit conversions library.

This package provides tools for working with physical units, quantities (values with units),
and conversions.

Core Components:
    Unit: Represents a unit (e.g., meters, seconds, kg*m/s²)
    Quantity: A value with units (e.g., 5 meters, 10 seconds)
        - Supports value_base parameter for custom base values (e.g., thousands, millions)
    NamedUnit: Enumeration of named units with predefined conversions.
    
Factory Functions:
    unit(): Create a custom unit of measurement from a unit abbreviation strings,
    or instantiate a unit of measurement selected from the list of NamedUnits.
    quantity(): Create quantities, which are values with units.
    
Conversion:
    convert(): Convert values between compatible units.

Examples:
    # Create units
    >>> from units import unit, NamedUnit
    >>> speed_unit = unit('m/s')
    >>> length_unit = unit(NamedUnit.METER)
    
    # Create quantities
    >>> from units import quantity, Quantity
    >>> distance = quantity(100, NamedUnit.METER)
    >>> time = quantity(10, 's')
    >>> speed = distance / time
    
    # Use value_base for custom scaling (e.g., express in thousands)
    >>> from units import unit, Quantity
    >>> population = Quantity(250, unit('people'), value_base=1000)  # 250k people
    >>> print(f"{population.normal_value} people")  # 250000.0 people
    
    # Convert values
    >>> from units import convert, NamedUnit
    >>> feet_value = convert(5, NamedUnit.METER, NamedUnit.FOOT)
    >>> print(f"5 meters = {feet_value:.2f} feet")
"""

# Import core classes
from units.unit import Unit, factory as unit_factory
from units.quantity import Quantity
from units.named_unit import NamedUnit
from units.conversion import convert

# Create intuitive factory functions
def unit(unit_spec):
    """
    Create a Unit from a string abbreviation or NamedUnit.

    Args:
        unit_spec (str|NamedUnit): Unit specification
            - String: 'kg*m/s*s', 'm/s', 'ft', etc.
            - NamedUnit: NamedUnit.METER, NamedUnit.SECOND, etc.

    Returns:
        Unit: A Unit object

    Examples:
        >>> speed_unit = unit('m/s')
        >>> time_unit = unit(NamedUnit.DAYS)
        >>> area_unit = unit('m*m')
    """
    return unit_factory(unit_spec)

def quantity(value, unit_spec):
    """
    Create a Quantity, i.e. a value with a unit.
    
    Args:
        value (float|int): The numerical value
        unit_spec (str|NamedUnit|Unit): The unit specification
            - String: 'kg*m/s*s', 'm/s', 'ft', etc.
            - NamedUnit: NamedUnit.METER, NamedUnit.SECOND, etc.
            - Unit: An existing Unit object
    
    Returns:
        Quantity: A Quantity object with value and units
        
    Examples:
        >>> distance = quantity(100, NamedUnit.METER)
        >>> speed = quantity(25, 'm/s')
        >>> volume = quantity(70, unit(NamedUnit.ACRE_FOOT))
    """
    if isinstance(unit_spec, Unit):
        unit_obj = unit_spec
    else:
        unit_obj = unit_factory(unit_spec)
    return Quantity(value, unit_obj)

# Export the main API
__all__ = [
    # Core classes
    'Unit',
    'Quantity', 
    'NamedUnit',

    # Factory functions
    'unit',
    'quantity',

    # Conversion
    'convert',
]
