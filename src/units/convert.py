'''Conversion utilities.'''
from units.unit import factory
from units.named_unit import NamedUnit
from units.categories import CONVERSION_FUNCTIONS

def convert(value: float, from_unit: NamedUnit|str, to_unit: NamedUnit|str) -> float:
    '''
    Convert units.
    
    Returns: (float) Converted value.
    
    Raises:
        ValueError: 
            If from_unit or to_unit is not a valid unit.
        NotImplementedError: 
            This is a developer error and should not happen.
    '''
    # StrEnum members (NamedUnit) are also instances of str. Only resolve strings
    # that are not already NamedUnit instances.
    if not isinstance(to_unit, NamedUnit) and isinstance(to_unit, str):
        unit = factory(to_unit)
        if not unit.named_unit:
            # try matching by enum member name (e.g., 'seconds' -> NamedUnit.SECONDS)
            try:
                to_unit = NamedUnit(to_unit)  # attempt direct conversion (may raise ValueError)
            except ValueError as exc:
                name = to_unit.upper()
                if name in NamedUnit.__members__:
                    to_unit = NamedUnit[name]
                else:
                    raise ValueError(f'to_unit {to_unit} is not a valid named unit.') from exc
        else:
            to_unit = unit.named_unit
    if not isinstance(from_unit, NamedUnit) and isinstance(from_unit, str):
        unit = factory(from_unit)
        if not unit.named_unit:
            try:
                from_unit = NamedUnit(from_unit)
            except ValueError as exc:
                name = from_unit.upper()
                if name in NamedUnit.__members__:
                    from_unit = NamedUnit[name]
                else:
                    raise ValueError(f'from_unit {from_unit} is not a valid named unit.') from exc
        else:
            from_unit = unit.named_unit
    unit_type = from_unit.unit_type
    # Only short-circuit identity when both are NamedUnit instances
    if isinstance(from_unit, NamedUnit) and isinstance(to_unit, NamedUnit) and from_unit == to_unit:
        return value
    f = CONVERSION_FUNCTIONS.get(unit_type)
    if f:
        return f(value, from_unit, to_unit)
    raise NotImplementedError(
        f'Conversion for unit type {unit_type} is not implemented.')
