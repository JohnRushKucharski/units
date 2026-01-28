# '''
# Named unit constants and map to category conversion functions.
# '''
# from enum import Enum

# from units import time
# from units import length
# from units import area
# from units import volume
# from units.named_unit import NamedUnit

# class Category(Enum):
#     '''Categories of named units.'''
#     TIME = {
#         NamedUnit.SECONDS,
#         NamedUnit.MINUTES,
#         NamedUnit.HOURS,
#         NamedUnit.DAYS}
#     LENGTH = {}
#     AREA = {}
#     VOLUME = {}
#     UNNAMED = {}

# TIME_UNITS = {
#     NamedUnit.SECONDS,
#     NamedUnit.MINUTES,
#     NamedUnit.HOURS,
#     NamedUnit.DAYS
#     }

# LENGTH_UNITS = {
#     NamedUnit.MILLIMETER,
#     NamedUnit.CENTIMETER,
#     NamedUnit.METER,
#     NamedUnit.KILOMETER,
#     NamedUnit.INCH,
#     NamedUnit.FOOT,
#     NamedUnit.YARD,
#     NamedUnit.MILE,
# }

# AREA_UNITS = {
#     NamedUnit.SQUARE_MILLIMETER,
#     NamedUnit.SQUARE_CENTIMETER,
#     NamedUnit.SQUARE_METER,
#     NamedUnit.SQUARE_KILOMETER,
#     NamedUnit.SQUARE_INCH,
#     NamedUnit.SQUARE_FOOT,
#     NamedUnit.SQUARE_YARD,
#     NamedUnit.SQUARE_MILE,
#     NamedUnit.ACRE,
# }

# VOLUME_UNITS = {
#     NamedUnit.CUBIC_MILLIMETER,
#     NamedUnit.CUBIC_CENTIMETER,
#     NamedUnit.CUBIC_METER,
#     NamedUnit.CUBIC_KILOMETER,
#     NamedUnit.CUBIC_INCH,
#     NamedUnit.CUBIC_FOOT,
#     NamedUnit.CUBIC_YARD,
#     NamedUnit.LITER,
#     NamedUnit.GALLON,
#     NamedUnit.ACRE_FOOT,
# }

# UNIT_CATEGORIES = {
#     Category.TIME: TIME_UNITS,
#     Category.LENGTH: LENGTH_UNITS,
#     Category.AREA: AREA_UNITS,
#     Category.VOLUME: VOLUME_UNITS,
# }

# BASE_UNITS = {
#     Category.TIME: NamedUnit.SECONDS,
#     Category.LENGTH: NamedUnit.METER,
#     Category.AREA: NamedUnit.SQUARE_METER,
#     Category.VOLUME: NamedUnit.CUBIC_METER,
# }

# CONVERSION_FUNCTIONS = {
#     Category.TIME: time.convert,
#     Category.LENGTH: length.convert,
#     Category.AREA: area.convert,
#     Category.VOLUME: volume.convert,
# }
