'''
Basic definition for units.

Units can be created from strings or NamedUnits.

Strings are parsed into a numerator and denominator,
from left to right with at most one division operator (/).

Ex.: to enter power in Watts (W) as base SI units, 
- Energy (in J) per unit of time (in s) i.e., W = J/s, where J is:
- Force (in N) times distance (in m) i.e., J = N*m, since f = m*a then N is:
- Mass (in kg) times acceleration, i.e., N = kg*a, where acceleration (a) is:
- Acceleration the change in velocity (in m/s) per unit of time (in s), i.e., a = (m/s)*(1/s) 

W = J/s, with J = N*m, and N = kg*(m/s)*(1/s) = kg*m/s*s so W = (kg*m/s*s)*m*(1/s)'
  = 'kg*m*m/s*s*s' is the correct entry (with a single division operator).
'''
from dataclasses import dataclass, field

from units.named_unit import Category, NamedUnit

def parse_units(units: str) -> tuple[list[str], list[str]]:
    '''
    Parse a unit string into numerator and denominator.
    
    Args:
    units(str): Units string, expects something like: 'kg*m*m/s*s*s'
    
    Returns: (tuple) (numerator: list[str], denominator: list[str])
        i.e., 'kg*m*m/s*s*s' => (['kg', 'm', 'm'], ['s', 's', 's'])
    
    Raises:
        ValueError: If units string is invalid.
            ex.: 'kg*m*m/s*s/s*s' (more than one division operator not permitted).
    
    Notes:
        Parsing performed left to right, without support for order of operations
        (i.e., parentheses are not supported), so inputs must be simplified to contain
        at most a single division operator.
    '''
    split = units.split('/')
    match len(split):
        case 1:
            # numerator only
            return (split[0].split('*'), [])
        case 2:
            # numerator and denominator
            return (split[0].split('*'), split[1].split('*'))
        case _:
            raise ValueError(f'Invalid unit: {units}. Unit can have at most one "/".')

def cancel_units(numerator: list[str], denominator: list[str]) -> tuple[list[str], list[str]]:
    '''Cancel units from the numerator and denominator.'''
    for unit in list(numerator):
        if unit in denominator:
            numerator.remove(unit)
            denominator.remove(unit)
    return (numerator, denominator)

def validate_part(part: list[str]) -> None:
    '''Validate a unit part.'''
    for unit in part:
        if '*' in unit or '/' in unit:
            raise ValueError(f'''Invalid units: {part}.
                             Unit numerator or denominator cannot contain:
                             multiplication (*) or division (/) operators.''')

def same_unit_parts(part1: list[str], part2: list[str]) -> bool:
    '''Check if two unit parts (i.e. numerator or denominator) are the same.'''
    return sorted(part1) == sorted(part2)

@dataclass
class Unit:
    '''A unit, with numerator and denominator.'''
    numerator: list[str] = field(default_factory=list)
    denominator: list[str] = field(default_factory=list)
    named_unit: NamedUnit|None = None

    def __post_init__(self) -> None:
        if self.named_unit:
            num, den = parse_units(self.named_unit.value)
            self.numerator = num
            self.denominator = den
        else:
            self.named_unit = named_unit_from_unit_string(self.unit_string)

    @property
    def category(self) -> Category|None:
        '''Return the category of the unit, or None if unnamed.'''
        return self.named_unit.category if self.named_unit else None
    @property
    def base_unit(self) -> NamedUnit|None:
        '''Return the base unit string, or None if unnamed.'''
        return self.named_unit.base_unit if self.named_unit else None
    @property
    def unit_string(self) -> str:
        '''Return the unit string.'''
        num = '*'.join(self.numerator)
        den = '*'.join(self.denominator)
        if num and den:
            return f"{num}/{den}"
        if den:
            return f"/{den}"
        return num

    def __eq__(self, other: object) -> bool:
        '''
        Check if two units are equal.
        
        Args:
            other (Unit|NamedUnit): The other unit to compare to.
        
        Returns: (bool) True if the units are equal, False otherwise.
        
        Raises:
            NotImplementedError: If other is not a Unit or NamedUnit.
        '''
        # convert to Unit, if NamedUnit.
        if isinstance(other, NamedUnit):
            other = factory(other)
        # neither NamedUnit nor Unit - cannot compare.
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot compare Unit with {type(other)}.')
        return (same_unit_parts(self.numerator, other.numerator) and
                same_unit_parts(self.denominator, other.denominator))

    def __ne__(self, other: object) -> bool:
        '''
        Check if two units are not equal.
        
        Args:
            other (Unit|NamedUnit): The other unit to compare to.
        
        Returns: (bool) True if the units are not equal, False otherwise.
        
        Raises:
            NotImplementedError: If other is not a Unit or NamedUnit.
        '''
        if isinstance(other, NamedUnit):
            other = factory(other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot compare Unit with {type(other)}.')
        return not self.__eq__(other)

    def __add__(self, other: object) -> 'Unit':
        '''
        Add two units.
        
        Args:
            other (Unit|NamedUnits): The other unit to add.
        
        Returns: (Unit) A new unit with the same numerator and denominator.
        
        Raises:
            NotImplementedError: If other is not a Unit or NamedUnit.
            ValueError: If the units are not the same.
        '''
        # Convert to Unit, if NamedUnit.
        if isinstance(other, NamedUnit):
            other = Unit(named_unit=other)
        # Neither NamedUnit nor Unit - cannot compare.
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot add Unit with {type(other)}.')
        # Requires equality of units.
        if not self.__eq__(other):
            raise ValueError(f'''Cannot add units:
                             {self.unit_string} and
                             {other.unit_string}.''')
        return self

    def __sub__(self, other: object) -> 'Unit':
        '''
        Subtract two units.
        
        Args:
            other (Unit|NamedUnits): The other unit to subtract.
        
        Returns: (Unit) A new unit with the same numerator and denominator.
            
        Raises:
            NotImplementedError: If other is not a Unit or NamedUnit.
            ValueError: If the units are not the same.
        '''
        if isinstance(other, NamedUnit):
            other = Unit(named_unit=other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot subtract Unit with {type(other)}.')
        if not self.__eq__(other):
            raise ValueError(f'''Cannot subtract units:
                             {self.unit_string} and
                             {other.unit_string}.''')
        return self

    def __mul__(self, other: object) -> 'Unit':
        '''
        Multiply two units.

        Args:
            other (Unit|NamedUnit): The other unit to multiply.

        Returns: a new unit with the combined numerator and denominator.
            ex.: m/s * s = m*s/s = m
                 m/s * m/s = m*m/s*s
            Scales are multiplied: (1000*m) * (100*m) = 100000*m*m
            If units are from the same category, other is converted to self's unit first:
                km * m => km * (0.001*km) = 0.001*km*km

        Raises:
            NotImplementedError: If other is not a Unit.
        '''
        if isinstance(other, NamedUnit):
            other = Unit(named_unit=other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot multiply Unit with {type(other)}.')
        num, den = cancel_units(self.numerator + other.numerator,
                                self.denominator + other.denominator)
        return Unit(num, den)

    def __truediv__(self, other: object) -> 'Unit':
        '''
        Divide two units.

        Args:
            other (Unit|NamedUnit): The other unit to divide by.

        Returns: a new unit with the combined numerator and denominator.
            ex.: m/s / s = m
                 m/s / m/s = (no units)
            Scales are divided: (1000*m) / (100*m) = 10
            If units are from the same category, other is converted to self's unit first:
                km / m => km / (0.001*km) = 1000 (dimensionless)

        Raises:
            NotImplementedError: If other is not a Unit.
        '''
        if isinstance(other, NamedUnit):
            other = Unit(named_unit=other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot divide Unit with {type(other)}.')
        num, den = cancel_units(self.numerator + other.denominator,
                                self.denominator + other.numerator)
        return Unit(num, den)

    def __pow__(self, power: int|float) -> 'Unit':
        '''
        Raise a unit to an integer power (positive, negative, or zero).

        Note: the units are altered to represent a area, volume, etc.
            ex.: m raised to the power of 2 becomes 'm*m',
                 m/s raised to the power of 3 becomes m*m*m/s*s*s.
            Negative powers invert the units: m^-1 becomes 1/m,
                 m/s raised to the power of -1 becomes s/m.

        Args:
            power (int|float): Must be an integer value. Floats are accepted
                               but will be rejected if not integer values.

        Raises:
            NotImplementedError: If power is not an integer or integer-valued float.
        '''
        # Check that power is an integer or integer-valued float
        if isinstance(power, float) and not power.is_integer():
            raise NotImplementedError(
                f'Fractional powers are not supported: {power}. '
                'Only integer powers are supported.'
            )

        power_int = int(power)

        # Handle zero power - return dimensionless unit
        if power_int == 0:
            return Unit([], [])

        # Handle negative power - invert the unit then apply positive power
        if power_int < 0:
            return self.invert() ** (-power_int)

        # Handle positive integer power
        num, den = cancel_units(self.numerator * power_int,
                                self.denominator * power_int)
        return Unit(num, den)

    def invert(self) -> 'Unit':
        '''Invert a unit. Scale becomes 1/scale.'''
        return Unit(self.denominator, self.numerator)

def factory(unit: str|NamedUnit) -> Unit:
    '''
    Factory function to create a Unit from an abbreviation string or NamedUnit.

    Args:
        unit (str|NamedUnit):
            Unit abbreviation string, e.g., 'kg*m/s*s' or
            NamedUnit enum member.

    Returns:
        Unit: The created Unit object.

    Raises:
        ValueError: If the abbreviation is invalid.
    '''
    if isinstance(unit, NamedUnit):
        return Unit(named_unit=unit)
    return unit_from_abbreviation(unit)

def unit_from_abbreviation(abbreviation: str) -> Unit:
    '''
    Factory function to create a Unit from an abbreviation string.

    Args:
        abbreviation (str): Unit abbreviation string, e.g., 'kg*m/s*s'

    Returns:
        Unit: The created Unit object.

    Raises:
        ValueError: If the abbreviation is invalid.
    '''
    num, den = parse_units(abbreviation)
    for part in [num, den]:
        validate_part(part)
    num, den = cancel_units(num, den)
    # unit_name is set to None initially.
    unit = Unit(num, den)
    if unit.named_unit:
        return unit
    # no matching unit_string, try named_unit unit name.
    named_unit = named_unit_from_unit_name(abbreviation)
    if named_unit:
        return Unit(named_unit=named_unit)
    return unit

def named_unit_from_unit_string(unit_string: str)-> NamedUnit|None:
    '''
    Attempt to identify a NamedUnit from an abbreviation string.

    Args:
        abbreviation (str): The unit abbreviation string.
    Returns:
        NamedUnit|None: The matching NamedUnit, or None if not found.
    '''
    for named_unit in NamedUnit:
        if named_unit.value == unit_string:
            return named_unit
    return None

def named_unit_from_unit_name(possible_name: str) -> NamedUnit|None:
    '''
    Attempt to identify a NamedUnit from a string name.

    Args:
        possible_name (str): The possible NamedUnit name.
    Returns:
        NamedUnit|None: The matching NamedUnit, or None if not found.
    '''
    try:
        return Unit(named_unit=NamedUnit(possible_name)).named_unit
    except ValueError:
        name = possible_name.upper()
        return Unit(named_unit=NamedUnit[name]).named_unit if name in NamedUnit.__members__ else None # pylint: disable=line-too-long
