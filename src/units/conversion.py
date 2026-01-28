'''Conversion utilities.'''
from units.unit import factory
from units import time, length, area, volume
from units.named_unit import NamedUnit, Category

CONVERSION_FUNCTIONS = {
    Category.TIME: time.convert,
    Category.LENGTH: length.convert,
    Category.AREA: area.convert,
    Category.VOLUME: volume.convert,
}

def identify_unit(unit: NamedUnit|str)->NamedUnit|None:
    '''
    Returns representation of unit as NamedUnit, or None if unit is unnamed.
    '''
    if unit is None:
        return None
    if isinstance(unit, NamedUnit):
        return unit
    # recursively resolve string to NamedUnit
    return identify_unit(factory(unit).named_unit)

def convert(value: float, from_unit: NamedUnit|str, to_unit: NamedUnit|str) -> float:
    '''
    Convert values between compatible units.
    '''
    to_unit = identify_unit(to_unit)
    from_unit = identify_unit(from_unit)
    # Identical units, inc None == None.
    if to_unit == from_unit:
        return value
    # One (not both) of units is unnamed.
    if to_unit is None or from_unit is None:
        raise ValueError(f'Cannot convert unnamed and named units: {from_unit} to {to_unit}.')
    # Both named units but not same category.
    if from_unit.category != to_unit.category:
        raise ValueError(
            f'Incompatible unit categories: {from_unit.category} to {to_unit.category}.')
    # Attempt conversion.
    f = CONVERSION_FUNCTIONS.get(from_unit.category)
    if f:
        return f(value, from_unit, to_unit)
    raise NotImplementedError(f'Conversion for unit type {from_unit.category} is not implemented.')
