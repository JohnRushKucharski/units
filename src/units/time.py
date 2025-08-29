'''
Time Conversions.
'''
from units.named_unit import NamedUnit

UNIT_TO_SECONDS = {
    NamedUnit.SECONDS: 1,
    NamedUnit.MINUTES: 60,
    NamedUnit.HOURS: 3600,
    NamedUnit.DAYS: 86400
    }

def convert(value: float, from_unit: NamedUnit, to_unit: NamedUnit) -> float:
    '''
    Convert time units.
    
    Returns: (float) Converted value.
    
    Raises:
        ValueError: 
            If from_unit or to_unit is not a valid time unit.
    '''
    if from_unit not in UNIT_TO_SECONDS:
        raise ValueError(f'from_unit {from_unit} is not a valid time unit.')
    if to_unit not in UNIT_TO_SECONDS:
        raise ValueError(f'to_unit {to_unit} is not a valid time unit.')
    value_in_seconds = value * UNIT_TO_SECONDS[from_unit]
    return value_in_seconds / UNIT_TO_SECONDS[to_unit]
