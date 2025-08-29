'''
Volume conversions (derived from length units).
'''
from units.named_unit import NamedUnit

# Use cubic meters as base
UNIT_TO_CUBIC_METERS = {
    NamedUnit.CUBIC_MILLIMETER: 0.001 * 0.001 * 0.001,
    NamedUnit.CUBIC_CENTIMETER: 0.01 * 0.01 * 0.01,
    NamedUnit.CUBIC_METER: 1.0,
    NamedUnit.CUBIC_KILOMETER: 1000.0 * 1000.0 * 1000.0,
    NamedUnit.CUBIC_INCH: 0.0254 * 0.0254 * 0.0254,
    NamedUnit.CUBIC_FOOT: 0.3048 * 0.3048 * 0.3048,
    NamedUnit.CUBIC_YARD: 0.9144 * 0.9144 * 0.9144,
    NamedUnit.LITER: 0.001,  # 1 liter = 0.001 cubic meters
    NamedUnit.GALLON: 0.003785411784,  # 1 US gallon = 0.003785411784 cubic meters
    NamedUnit.ACRE_FOOT: 1233.48183754752,  # 1 acre-foot = 1233.48... m³
}


def convert(value: float, from_unit: NamedUnit, to_unit: NamedUnit) -> float:
    '''Convert volume units.'''
    if from_unit not in UNIT_TO_CUBIC_METERS:
        raise ValueError(f'from_unit {from_unit} is not a valid volume unit.')
    if to_unit not in UNIT_TO_CUBIC_METERS:
        raise ValueError(f'to_unit {to_unit} is not a valid volume unit.')
    value_in_cubic_meters = value * UNIT_TO_CUBIC_METERS[from_unit]
    return value_in_cubic_meters / UNIT_TO_CUBIC_METERS[to_unit]
