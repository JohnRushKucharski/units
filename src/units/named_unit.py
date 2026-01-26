'''Lists named units and their abbreviations.'''
from enum import StrEnum

class NamedUnit(StrEnum):
    '''Units with supported conversions and their abbreviations.'''
    # Time Units.
    SECONDS = "s"
    MINUTES = "min"
    HOURS = "h"
    DAYS = "d"
    # Length Units.
    MILLIMETER = "mm"
    CENTIMETER = "cm"
    METER = "m"
    KILOMETER = "km"
    INCH = "in"
    FOOT = "ft"
    YARD = "yd"
    MILE = "mi"
    # Area Units (squared length units).
    SQUARE_MILLIMETER = "mm*mm"
    SQUARE_CENTIMETER = "cm*cm"
    SQUARE_METER = "m*m"
    SQUARE_KILOMETER = "km*km"
    SQUARE_INCH = "in*in"
    SQUARE_FOOT = "ft*ft"
    SQUARE_YARD = "yd*yd"
    SQUARE_MILE = "mi*mi"
    ACRE = "ac"
    # Volume Units (cubed length units).
    CUBIC_MILLIMETER = "mm*mm*mm"
    CUBIC_CENTIMETER = "cm*cm*cm"
    CUBIC_METER = "m*m*m"
    CUBIC_KILOMETER = "km*km*km"
    CUBIC_INCH = "in*in*in"
    CUBIC_FOOT = "ft*ft*ft"
    CUBIC_YARD = "yd*yd*yd"
    LITER = "L"
    GALLON = "gal"
    ACRE_FOOT = "ac*ft"

    @property
    def unit_type(self) -> str:
        '''Return the type of the unit as a string.'''
        # Time units
        if self in {
            NamedUnit.SECONDS,
            NamedUnit.MINUTES,
            NamedUnit.HOURS,
            NamedUnit.DAYS}:
            return "TIME"
        # Length units
        if self in {
            NamedUnit.MILLIMETER,
            NamedUnit.CENTIMETER,
            NamedUnit.METER,
            NamedUnit.KILOMETER,
            NamedUnit.INCH,
            NamedUnit.FOOT,
            NamedUnit.YARD,
            NamedUnit.MILE,
        }:
            return "LENGTH"
        # Area units
        if self in {
            NamedUnit.SQUARE_MILLIMETER,
            NamedUnit.SQUARE_CENTIMETER,
            NamedUnit.SQUARE_METER,
            NamedUnit.SQUARE_KILOMETER,
            NamedUnit.SQUARE_INCH,
            NamedUnit.SQUARE_FOOT,
            NamedUnit.SQUARE_YARD,
            NamedUnit.SQUARE_MILE,
            NamedUnit.ACRE,
        }:
            return "AREA"
        # Volume units
        if self in {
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
        }:
            return "VOLUME"
        return "UNNAMED"
