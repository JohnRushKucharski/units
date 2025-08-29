'''
Named unit constants and map to category conversion functions.
'''
from units import time
from units import length
from units import area
from units import volume
from units.named_unit import NamedUnit

TIME_UNITS = {
    NamedUnit.SECONDS,
    NamedUnit.MINUTES,
    NamedUnit.HOURS,
    NamedUnit.DAYS
    }

LENGTH_UNITS = {
    NamedUnit.MILLIMETER,
    NamedUnit.CENTIMETER,
    NamedUnit.METER,
    NamedUnit.KILOMETER,
    NamedUnit.INCH,
    NamedUnit.FOOT,
    NamedUnit.YARD,
    NamedUnit.MILE,
}

UNIT_CATEGORIES = {
    'TIME': TIME_UNITS,
    'LENGTH': LENGTH_UNITS,
    'AREA': {
        NamedUnit.SQUARE_MILLIMETER,
        NamedUnit.SQUARE_CENTIMETER,
        NamedUnit.SQUARE_METER,
        NamedUnit.SQUARE_KILOMETER,
        NamedUnit.SQUARE_INCH,
        NamedUnit.SQUARE_FOOT,
        NamedUnit.SQUARE_YARD,
        NamedUnit.SQUARE_MILE,
        NamedUnit.ACRE,
    },
    'VOLUME': {
        NamedUnit.CUBIC_MILLIMETER,
        NamedUnit.CUBIC_CENTIMETER,
        NamedUnit.CUBIC_METER,
        NamedUnit.CUBIC_KILOMETER,
        NamedUnit.CUBIC_INCH,
        NamedUnit.CUBIC_FOOT,
        NamedUnit.CUBIC_YARD,
        NamedUnit.LITER,
        NamedUnit.GALLON,
        NamedUnit.ACRE_FOOT,
    },
    # 'AREA': _MASS_UNITS_,
    # 'VOLUME': _VOLUME_UNITS_
}
CONVERSION_FUNCTIONS = {
    'TIME': time.convert,
    'LENGTH': length.convert,
    'AREA': area.convert,
    'VOLUME': volume.convert,
}
