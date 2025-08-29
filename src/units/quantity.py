'''Value with units.'''
from dataclasses import dataclass #, field

from units.unit import Unit, factory #, new_unit_from_named_unit
from units.named_unit import NamedUnit
from units.categories import CONVERSION_FUNCTIONS

@dataclass
class Quantity[T: int|float]:
    '''A value with units.'''
    value: T
    unit: Unit

    def __eq__(self, other: object) -> bool:
        '''
        Check if two quantities are equal.
        
        Args:
            other (Quantity|T): The other quantity or value to compare to.
        
        Returns: (bool) True if the quantities are equal, False otherwise.
        '''
        if isinstance(other, Quantity):
            return self.value == other.value and self.unit == other.unit
        return self.value == other

    def __ne__(self, other: object) -> bool:
        '''
        Check if two quantities are not equal.
        
        Args:
            other (Quantity|T): The other quantity or value to compare to.
        
        Returns: (bool) True if the quantities are not equal, False otherwise.
        '''
        return not self.__eq__(other)

    def __add__(self, other: object) -> 'Quantity':
        '''
        Add two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to add.
        
        Returns: (Quantity) A new quantity with the summed value and the same unit.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
            ValueError: If the units are not the same.
        '''
        if isinstance(other, Quantity):
            if self.unit != other.unit:
                raise ValueError(f'''Cannot add quantities with different units:
                                 {self.unit.unit_string} and
                                 {other.unit.unit_string}.''')
            return Quantity(self.value + other.value, self.unit)
        if isinstance(self.value, (int, float)) and isinstance(other, (int, float)):
            return Quantity(self.value + other, self.unit)
        raise NotImplementedError(f'Cannot add Quantity with {type(other)}.')

    def __sub__(self, other: object) -> 'Quantity':
        '''
        Subtract two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to subtract.
        
        Returns: (Quantity) A new quantity with the subtracted value and the same unit.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
            ValueError: If the units are not the same.
        '''
        if isinstance(other, Quantity):
            if self.unit != other.unit:
                raise ValueError(f'''Cannot subtract quantities with different units:
                                 {self.unit.unit_string} and
                                 {other.unit.unit_string}.''')
            return Quantity(self.value - other.value, self.unit)
        if isinstance(self.value, (int, float)) and isinstance(other, (int, float)):
            return Quantity(self.value - other, self.unit)
        raise NotImplementedError(f'Cannot subtract Quantity with {type(other)}.')

    def __mul__(self, other: object) -> 'Quantity':
        '''
        Multiply two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to multiply.
        
        Returns: (Quantity) A new quantity with the multiplied value and combined units.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
        '''
        if isinstance(other, Quantity):
            new_value = self.value * other.value
            new_unit = self.unit * other.unit
            return Quantity(new_value, new_unit)
        if isinstance(other, (int, float)):
            return Quantity(self.value * other, self.unit)
        raise NotImplementedError(f'Cannot multiply Quantity with {type(other)}.')

    def __truediv__(self, other: object) -> 'Quantity':
        '''
        Divide two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to divide by.
        
        Returns: (Quantity) A new quantity with the divided value and combined units.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
        '''
        if isinstance(other, Quantity):
            new_value = self.value / other.value
            new_unit = self.unit / other.unit
            return Quantity(new_value, new_unit)
        if isinstance(other, (int, float)):
            return Quantity(self.value / other, self.unit)
        raise NotImplementedError(f'Cannot divide Quantity with {type(other)}.')

    def __pow__(self, power: int) -> 'Quantity':
        '''
        Raise quantity to a power.
        
        Args:
            power (int): The power to raise the quantity to.
        
        Returns: (Quantity) A new quantity with the value and unit raised to the integer power.
        
        Raises:
            NotImplementedError: If power is not an int.
        '''
        return Quantity(self.value ** power, self.unit ** power)

    def convert(self, to_unit: NamedUnit) -> 'Quantity':
        '''
        Convert quantity with a named unit to a different named unit.
        
        Args:
            to_unit (NamedUnit): The unit to convert to.
        
        Returns: (Quantity) A new quantity with the converted value and unit.
        
        Raises:
            ValueError: If the units are not compatible.
            NotImplementedError: If conversion is not implemented.
        '''
        if not isinstance(to_unit, NamedUnit):
            raise NotImplementedError(f'Cannot convert to non-NamedUnit: {to_unit}')
        if self.unit.named_unit is None:
            raise ValueError(
                f'Cannot convert quantity with unnamed units: {self.unit.unit_string}.')
        f = CONVERSION_FUNCTIONS.get(self.unit.named_unit.unit_type)
        if f is None:
            raise NotImplementedError(
                f'Conversion for unit type {self.unit.named_unit.unit_type} is not implemented.')
        new_value = f(self.value, self.unit.named_unit, to_unit)
        new_unit = factory(to_unit)
        return Quantity(new_value, new_unit)
