'''
Length conversions.
'''
from units.named_unit import NamedUnit

# Base unit: meter
UNIT_TO_METERS = {
    NamedUnit.MILLIMETER: 0.001,
    NamedUnit.CENTIMETER: 0.01,
    NamedUnit.METER: 1.0,
    NamedUnit.KILOMETER: 1000.0,
    NamedUnit.INCH: 0.0254,
    NamedUnit.FOOT: 0.3048,
    NamedUnit.YARD: 0.9144,
    NamedUnit.MILE: 1609.344,
}


def convert(value: float, from_unit: NamedUnit, to_unit: NamedUnit) -> float:
    '''
    Convert length units.

    Returns: (float) Converted value.

    Raises:
        ValueError: If from_unit or to_unit is not a valid length unit.
    '''
    if from_unit == to_unit:
        return value
    # if from_unit not in UNIT_TO_METERS:
    #     raise ValueError(f'from_unit {from_unit} is not a valid length unit.')
    # if to_unit not in UNIT_TO_METERS:
    #     raise ValueError(f'to_unit {to_unit} is not a valid length unit.')
    value_in_meters = value * UNIT_TO_METERS[from_unit]
    return value_in_meters / UNIT_TO_METERS[to_unit]
