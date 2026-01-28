'''Lists named units and their abbreviations.'''
from enum import Enum, StrEnum

class Category(Enum):
    '''Categories of units.'''
    TIME = "Time"
    LENGTH = "Length"
    AREA = "Area"
    VOLUME = "Volume"
    # UNNAMED = "Unnamed"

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
    # #  Unnamed Units.
    # UNNAMED = "unnamed"

    @classmethod
    def time_units(cls) -> set['NamedUnit']:
        '''Return the set of time units.'''
        return {
            cls.SECONDS,
            cls.MINUTES,
            cls.HOURS,
            cls.DAYS
        }
    @classmethod
    def length_units(cls) -> set['NamedUnit']:
        '''Return the set of length units.'''
        return {
            cls.MILLIMETER,
            cls.CENTIMETER,
            cls.METER,
            cls.KILOMETER,
            cls.INCH,
            cls.FOOT,
            cls.YARD,
            cls.MILE,
        }
    @classmethod
    def area_units(cls) -> set['NamedUnit']:
        '''Return the set of area units.'''
        return {
            cls.SQUARE_MILLIMETER,
            cls.SQUARE_CENTIMETER,
            cls.SQUARE_METER,
            cls.SQUARE_KILOMETER,
            cls.SQUARE_INCH,
            cls.SQUARE_FOOT,
            cls.SQUARE_YARD,
            cls.SQUARE_MILE,
            cls.ACRE,
        }
    @classmethod
    def volume_units(cls) -> set['NamedUnit']:
        '''Return the set of volume units.'''
        return {
            cls.CUBIC_MILLIMETER,
            cls.CUBIC_CENTIMETER,
            cls.CUBIC_METER,
            cls.CUBIC_KILOMETER,
            cls.CUBIC_INCH,
            cls.CUBIC_FOOT,
            cls.CUBIC_YARD,
            cls.LITER,
            cls.GALLON,
            cls.ACRE_FOOT,
        }
    @classmethod
    def all_units(cls) -> set['NamedUnit']:
        '''Return the set of all named units.'''
        return (
            cls.time_units |
            cls.length_units |
            cls.area_units |
            cls.volume_units
        )

    @property
    def category(self) -> Category|None:
        '''Return the type of the unit as a string.'''
        # Time units
        if self in NamedUnit.time_units():
            return Category.TIME
        # Length units
        if self in NamedUnit.length_units():
            return Category.LENGTH
        # Area units
        if self in NamedUnit.area_units():
            return Category.AREA
        # Volume units
        if self in NamedUnit.volume_units():
            return Category.VOLUME
        # should be unreachable, unless unit is unassigned.
        return None
    @property
    def base_unit(self) -> 'NamedUnit':
        '''
        Return the base unit for this unit's category.

        Base units:
        - TIME: seconds (s)
        - LENGTH: meters (m)
        - AREA: square meters (m*m)
        - VOLUME: cubic meters (m*m*m)

        Returns:
            NamedUnit: The base unit for the category.
        '''
        if self.category == Category.TIME:
            return NamedUnit.SECONDS
        if self.category == Category.LENGTH:
            return NamedUnit.METER
        if self.category == Category.AREA:
            return NamedUnit.SQUARE_METER
        if self.category == Category.VOLUME:
            return NamedUnit.CUBIC_METER
        # should be unreachable, unless category is None and therefore category is unassigned.
        raise ValueError(f"Error for unit {self} and category {self.category}")
