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
from units.named_unit import NamedUnit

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

# def process_abbreviation(abbreviation: str) -> tuple[list[str], list[str]]:
#     '''Process a unit abbreviation into sorted numerator and denominator lists.'''
#     _num, _den = parse_units(abbreviation)
#     for part in [_num, _den]:
#         Unit.validate_part(part)
#     num, den = cancel_units(_num, _den)
#     return (sorted(num), sorted(den))

class Unit:
    '''A unit, with numerator and denominator.'''
    # numerator: list[str] = field(default_factory=list)
    # denominator: list[str] = field(default_factory=list)
    def __init__(self,
                 numerator: list[str], denominator: list[str],
                 named_unit: NamedUnit|None = None,
                 is_public_call: bool = True) -> None:
        if is_public_call:
            raise ValueError('Use unit.factory() or named_unit.factory() for construction.')
        self.numerator = numerator
        self.denominator = denominator
        self._named_unit = named_unit

    @property
    def named_unit(self) -> NamedUnit|None:
        '''Return the NamedUnit if it exists, otherwise None.'''
        if self._named_unit is not None:
            return self._named_unit
        for named_unit in NamedUnit:
            comp_unit = factory(named_unit)
            if self == comp_unit:
                self._named_unit = named_unit
                return named_unit
        return None

    # def __post_init__(self):
    #     '''Cancel units in the numerator and denominator.'''
    #     for part in [self.numerator, self.denominator]:
    #         self.validate_part(part)
    #     self.numerator, self.denominator = cancel_units(self.numerator, self.denominator)
    #     abbreviation = self.unit_string
    #     self.named_unit = named_unit_from_abbreviation(abbreviation)

    # @staticmethod
    # def validate_part(part: list[str]) -> None:
    #     '''Validate a unit part.'''
    #     for unit in part:
    #         if '*' in unit or '/' in unit:
    #             raise ValueError(f'''Invalid units: {part}.
    #                              Unit numerator or denominator cannot contain:
    #                              multiplication (*) or division (/) operators.''')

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
        if isinstance(other, NamedUnit):
            other = factory(other)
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
        if isinstance(other, NamedUnit):
            other = factory(other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot add Unit with {type(other)}.')
        if not self.__eq__(other):
            raise ValueError(f'''Cannot add units:
                             {self.unit_string} and
                             {other.unit_string}.''')
        return Unit(self.numerator, self.denominator,
                    self.named_unit, is_public_call=False)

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
            other = factory(other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot subtract Unit with {type(other)}.')
        if not self.__eq__(other):
            raise ValueError(f'''Cannot subtract units:
                             {self.unit_string} and
                             {other.unit_string}.''')
        return Unit(self.numerator, self.denominator,
                    self.named_unit, is_public_call=False)

    def __mul__(self, other: object) -> 'Unit':
        '''
        Multiply two units.
        
        Args:
            other (Unit|NamedUnit): The other unit to multiply.
        
        Returns: a new unit with the combined numerator and denominator.
            ex.: m/s * s = m*s/s = m
                 m/s * m/s = m*m/s*s
        
        Raises:
            NotImplementedError: If other is not a Unit.
        '''
        if isinstance(other, NamedUnit):
            other = factory(other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot multiply Unit with {type(other)}.')
        return Unit(self.numerator + other.numerator, self.denominator + other.denominator,
                    None, is_public_call=False)

    def __truediv__(self, other: object) -> 'Unit':
        '''
        Divide two units.
        
        Args:
            other (Unit|NamedUnit): The other unit to divide by.
            
        Returns: a new unit with the combined numerator and denominator.
            ex.: m/s / s = m
                 m/s / m/s = (no units)
                 
        Raises:
            NotImplementedError: If other is not a Unit.
        '''
        if isinstance(other, NamedUnit):
            other = factory(other)
        if not isinstance(other, Unit):
            raise NotImplementedError(f'Cannot divide Unit with {type(other)}.')
        num, den = cancel_units(self.numerator + other.denominator,
                                self.denominator + other.numerator)
        return Unit(num, den, None, is_public_call=False)

    def __pow__(self, power: int) -> 'Unit':
        '''
        Raise a unit to an integer power.
        
        Note: the units are altered to represent a area, volume, etc.
            ex.: m raised to the power of 2 becomes 'm*m',
                 m/s raised to the power of 3 becomes m*m*m/s*s*s.          
        '''
        if not isinstance(power, int):
            raise NotImplementedError(f'Cannot raise unit to non-integer power: {power}')
        return Unit(self.numerator * power,
                    self.denominator * power,
                    None, is_public_call=False)

    def invert(self) -> 'Unit':
        '''Invert a unit.'''
        return Unit(self.denominator,
                    self.numerator,
                    None, is_public_call=False)

def factory(abbreviation_or_named_unit: str|NamedUnit) -> Unit:
    '''
    Factory function to create a Unit from an abbreviation string or NamedUnit.
    
    Args:
        abbreviation_or_named_unit (str|NamedUnit): 
            Unit abbreviation string, e.g., 'kg*m/s*s' or
            NamedUnit enum member.
    
    Returns:
        Unit: The created Unit object.
    
    Raises:
        ValueError: If the abbreviation is invalid.
    '''
    if isinstance(abbreviation_or_named_unit, NamedUnit):
        return unit_from_named_unit(abbreviation_or_named_unit)
    return unit_from_abbreviation(abbreviation_or_named_unit)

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
    return Unit(num, den, None, is_public_call=False)

def unit_from_named_unit(named_unit: NamedUnit) -> Unit:
    '''
    Factory function to create a Unit from a NamedUnit.
    
    Args:
        named_unit (NamedUnit): The NamedUnit enum member.
    
    Returns:
        Unit: The created Unit object.
    '''
    num, den = parse_units(named_unit.value)
    # validation and cancellation not needed, NamedUnit is assumed valid
    return Unit(num, den, named_unit, is_public_call=False)
