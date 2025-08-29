'''
Area conversions (derived from length units).
'''
from units.named_unit import NamedUnit

# Use square meters as base
UNIT_TO_SQUARE_METERS = {
    NamedUnit.SQUARE_MILLIMETER: 0.001 * 0.001,
    NamedUnit.SQUARE_CENTIMETER: 0.01 * 0.01,
    NamedUnit.SQUARE_METER: 1.0,
    NamedUnit.SQUARE_KILOMETER: 1000.0 * 1000.0,
    NamedUnit.SQUARE_INCH: 0.0254 * 0.0254,
    NamedUnit.SQUARE_FOOT: 0.3048 * 0.3048,
    NamedUnit.SQUARE_YARD: 0.9144 * 0.9144,
    NamedUnit.SQUARE_MILE: 1609.344 * 1609.344,
    NamedUnit.ACRE: 4046.8564224,
}

def convert(value: float, from_unit: NamedUnit, to_unit: NamedUnit) -> float:
    '''Convert area units.'''
    if from_unit not in UNIT_TO_SQUARE_METERS:
        raise ValueError(f'from_unit {from_unit} is not a valid area unit.')
    if to_unit not in UNIT_TO_SQUARE_METERS:
        raise ValueError(f'to_unit {to_unit} is not a valid area unit.')
    value_in_sqm = value * UNIT_TO_SQUARE_METERS[from_unit]
    return value_in_sqm / UNIT_TO_SQUARE_METERS[to_unit]
