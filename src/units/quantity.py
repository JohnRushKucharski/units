'''Value with units.'''
from dataclasses import dataclass

from units.unit import Unit, factory
from units.named_unit import NamedUnit
from units.conversion import convert

@dataclass
class Quantity:
    '''A value with units.'''
    value: float
    unit: Unit
    value_base: float = 1.0

    @property
    def normal_value(self) -> float:
        '''
        Returns value with normal base value (e.g. base_value = 1.0).
        '''
        if self.value_base == 1.0:
            return self.value
        return self.value * self.value_base
    @property
    def base_unit(self) -> None|NamedUnit:
        '''
        Return the base unit for this quantity's unit category.

        Base units:
        - TIME: seconds (s)
        - LENGTH: meters (m)
        - AREA: square meters (m*m)
        - VOLUME: cubic meters (m*m*m)

        Returns:
            None|NamedUnit: The base unit for the category, or None if unnamed.
        '''
        return self.unit.base_unit if self.unit.named_unit else None
    @property
    def base_quantity(self) -> 'Quantity':
        '''
        Returns quantity with normal base value converted to base unit for named unit category.
        '''
        # Unnamed unit or named unit already in base units.
        if self.unit.named_unit == self.base_unit:
            return Quantity(self.normal_value, self.unit)
        return Quantity(
            convert(self.normal_value, self.unit.named_unit, self.base_unit),
            factory(self.base_unit))

    def __eq__(self, other: object) -> bool:
        '''
        Check if two quantities are equal. Compares quantities in base units.
        
        Args:
            other (Quantity): The other quantity or value to compare to.
        
        Returns: (bool) True if the quantities are equal, False otherwise.
        
        Examples:
            >>> q1 = Quantity(100, unit('m'))
            >>> q2 = Quantity(0.1, unit('km'))
            >>> q1 == q2
            True
        '''
        if isinstance(other, Quantity):
            a = self.base_quantity
            b = other.base_quantity
            return (a.value == b.value and a.unit == b.unit)
        return self.value == other

    def __ne__(self, other: object) -> bool:
        '''
        Check if two quantities are not equal.
        
        Args:
            other (Quantity|T): The other quantity or value to compare to.
        
        Returns: (bool) True if the quantities are not equal, False otherwise.
        '''
        return not self.__eq__(other)

    def is_same_unit_and_value_base(self, other: 'Quantity') -> bool:
        '''
        Check if two quantities have the same unit and value base.
        '''
        return self.unit == other.unit and self.value_base == other.value_base

    def __lt__(self, other: object) -> bool:
        '''
        Check if this quantity is less than another quantity, or value. 
        Compares quantities in base units. Other values are compared to self.value.
        
        Args:
            other (Quantity|object): The other quantity or value to compare to.
        
        Returns: (bool) True if this quantity is less than the other, False otherwise.
        '''
        if isinstance(other, Quantity):
            a = self.base_quantity
            b = other.base_quantity
            return (a.value < b.value and a.unit == b.unit)
        return self.value < other
    
    def __ge__(self, other: object) -> bool:
        '''
        Check if this quantity is greater than or equal to another quantity, or value. 
        Compares quantities in base units. Other values are compared to self.value.
        
        Args:
            other (Quantity|object): The other quantity or value to compare to.
        
        Returns: (bool) True if this quantity is greater than or equal to the other, False otherwise.
        '''
        return not self.__lt__(other) 
    
    def __gt__(self, other: object) -> bool:
        '''
        Check if this quantity is greater than another quantity, or value. 
        Compares quantities in base units. Other values are compared to self.value.
        
        Args:
            other (Quantity|object): The other quantity or value to compare to.
            
        Returns: (bool) True if this quantity is greater than the other, False otherwise.
        '''
        if isinstance(other, Quantity):
            a = self.base_quantity
            b = other.base_quantity
            return (a.value > b.value and a.unit == b.unit)
        return self.value > other
    
    def __le__(self, other: object) -> bool:
        '''
        Check if this quantity is less than or equal to another quantity, or value. 
        Compares quantities in base units. Other values are compared to self.value.
        
        Args:
            other (Quantity|object): The other quantity or value to compare to.
            
        Returns: (bool) True if this quantity is less than or equal to the other, False otherwise.
        '''
        return not self.__gt__(other)

    def __add__(self, other: object) -> 'Quantity':
        '''
        Add two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to add.
        
        Returns: (Quantity) A new quantity with the summed value and the same unit.
        
        Raises:
            ValueError: If the units are not the same.
        '''
        # Raw value, no units given.
        if isinstance(other, (int, float)):
            # assumes same base and units.
            return Quantity(self.value + other, self.unit, self.value_base)
        # Everything else must be a Quantity.
        if not isinstance(other, Quantity):
            raise NotImplementedError(f'Cannot add Quantity with {type(other)}.')
        # No conversion needed.
        if self.is_same_unit_and_value_base(other):
            return Quantity(self.value + other.value, self.unit, self.value_base)
        a = self.base_quantity
        b = other.base_quantity
        if a.unit != b.unit:
            raise ValueError(f'''Cannot add quantities with incompatible units:
                             {self.unit.unit_string} and {other.unit.unit_string}.''')
        return Quantity(
            convert(a.value + b.value, a.unit.named_unit, self.unit.named_unit) / self.value_base,
            self.unit, self.value_base)

    def __radd__(self, other: object) -> 'Quantity':
        '''
        Reverse addition: handle cases like 5 + Quantity.

        Args:
            other: The left operand (typically int or float).

        Returns: (Quantity) Same as Quantity + other.
        '''
        # Addition is commutative, so delegate to __add__
        return self.__add__(other)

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
        # Raw value, no units given.
        if isinstance(other, (int, float)):
            # assumes same base and units.
            return Quantity(self.value - other, self.unit, self.value_base)
        # Everything else must be a Quantity.
        if not isinstance(other, Quantity):
            raise NotImplementedError(f'Cannot subtract Quantity with {type(other)}.')
        # No conversion needed.
        if self.is_same_unit_and_value_base(other):
            return Quantity(self.value - other.value, self.unit, self.value_base)
        a = self.base_quantity
        b = other.base_quantity
        if a.unit != b.unit:
            raise ValueError(f'''Cannot substract quantities with incompatible units:
                             {self.unit.unit_string} and {other.unit.unit_string}.''')
        return Quantity(
            convert(a.value - b.value, a.unit.named_unit, self.unit.named_unit) / self.value_base,
            self.unit, self.value_base)

    def __rsub__(self, other: object) -> 'Quantity':
        '''
        Reverse subtraction: handle cases like 5 - Quantity.

        Args:
            other: The left operand (typically int or float).

        Returns: (Quantity) A quantity with value (other - self.value) and self's units.
        '''
        # For numbers: 5 - Quantity(3, m) = Quantity(2, m)
        if isinstance(other, (int, float)):
            return Quantity(other - self.value, self.unit, self.value_base)
        raise NotImplementedError(f'Cannot subtract Quantity from {type(other)}.')

    def is_dmls(self) -> bool:
        '''
        Check if the quantity is dimensionless (i.e. has no units).
        '''
        return self.unit.numerator == [] and self.unit.denominator == []

    def __mul__(self, other: object) -> 'Quantity':
        '''
        Multiply two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to multiply.
        
        Returns: (Quantity) A new quantity with the multiplied value and combined units.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
        '''
        # Raw value, no units given.
        if isinstance(other, (int, float)):
            # assumes same base and units.
            return Quantity(self.value * other, self.unit, self.value_base)
        if isinstance(other, Quantity):
            # Check if both are dimensionless (units won't change)
            if self.is_dmls() and other.is_dmls():
                # Both dimensionless: preserve value_base from self
                # Calculate using normal values, then scale back to self.value_base
                new_normal_value = self.normal_value * other.normal_value
                return Quantity(new_normal_value / self.value_base, self.unit, self.value_base)
            # units change, value base must be reset
            # same base units -> use common units (i.e. s*s not s*min).
            if self.base_unit == other.base_unit and self.base_unit is not None:
                converted_value = convert(other.normal_value,
                                          other.unit.named_unit, self.unit.named_unit)
                return Quantity(self.normal_value * converted_value,
                                self.unit * self.unit)
            return Quantity(self.normal_value * other.normal_value, self.unit * other.unit)
        raise NotImplementedError(f'Cannot multiply Quantity with {type(other)}.')

    def __rmul__(self, other: object) -> 'Quantity':
        '''
        Reverse multiplication: handle cases like 5 * Quantity.

        Args:
            other: The left operand (typically int or float).

        Returns: (Quantity) Same as Quantity * other.
        '''
        # Multiplication is commutative, so delegate to __mul__
        return self.__mul__(other)

    def __truediv__(self, other: object) -> 'Quantity':
        '''
        Divide two quantities.
        
        Args:
            other (Quantity|T): The other quantity or value to divide by.
        
        Returns: (Quantity) A new quantity with the divided value and combined units.
        
        Raises:
            NotImplementedError: If other is not a Quantity or T.
        '''
        # Raw value, no units given.
        if isinstance(other, (int, float)):
            # assumes same base and units.
            return Quantity(self.value / other, self.unit, self.value_base)
        if isinstance(other, Quantity):
            # Check if both are dimensionless (units won't change)
            if self.is_dmls() and other.is_dmls():
                # Both dimensionless: preserve value_base from self
                # Calculate using normal values, then scale back to self.value_base
                new_normal_value = self.normal_value / other.normal_value
                return Quantity(new_normal_value / self.value_base, self.unit, self.value_base)
            if self.base_unit == other.base_unit and self.base_unit is not None:
                converted_value = convert(other.normal_value,
                                          other.unit.named_unit, self.unit.named_unit)
                return Quantity(self.normal_value / converted_value, self.unit / self.unit)
            # Different categories: units change, so use normal_value
            return Quantity(self.normal_value / other.normal_value, self.unit / other.unit)
        if isinstance(other, (int, float)):
            return Quantity(self.value / other, self.unit)
        raise NotImplementedError(f'Cannot divide Quantity with {type(other)}.')

    def __rtruediv__(self, other: object) -> 'Quantity':
        '''
        Reverse division: handle cases like 100 / Quantity.

        Args:
            other: The left operand (typically int or float).

        Returns: (Quantity) A quantity with value (other / self.value) and inverted units.

        Example:
            100 / Quantity(10, m) = Quantity(10, 1/m)
        '''
        # For numbers: 100 / Quantity(10, m) = Quantity(10, 1/m)
        if isinstance(other, (int, float)):
            # Units are inverted, so reset value_base to 1.0
            return Quantity(other / self.normal_value, self.unit.invert())
        raise NotImplementedError(f'Cannot divide {type(other)} by Quantity.')

    def __pow__(self, power: int|float) -> 'Quantity':
        '''
        Raise quantity to an integer power (positive, negative, or zero).

        Args:
            power (int|float): Must be an integer value. Floats are accepted
                               but will be rejected if not integer values.

        Returns: (Quantity) A new quantity with the value and unit raised to the power.

        Raises:
            NotImplementedError: If power is not an integer or integer-valued float.

        Examples:
            - Positive power: Quantity(2, m) ** 3 = Quantity(8, m*m*m)
            - Negative power: Quantity(2, s) ** -1 = Quantity(0.5, 1/s)
            - Zero power: Quantity(5, m) ** 0 = Quantity(1, dimensionless)

        Note:
            Uses normal_value for proper power calculation with value_base.
        '''
        # Check that power is an integer or integer-valued float
        if isinstance(power, float) and not power.is_integer():
            raise NotImplementedError(
                f'Fractional powers are not supported: {power}. '
                'Only integer powers are supported.'
            )
        new_unit = self.unit ** power
        # If dimensionless, preserve value_base (units don't change)
        if self.is_dmls():
            new_normal_value = self.normal_value ** power
            return Quantity(new_normal_value / self.value_base, new_unit, self.value_base)
        # Units change, reset value_base to 1.0
        new_value = self.normal_value ** power
        return Quantity(new_value, new_unit)

    def convert(self, to_unit: NamedUnit) -> 'Quantity':
        '''_summary_
        Converts quantities with named units to another compatible named unit.
        
        Raises:
            ValueError: If the units are not compatible.
            NotImplementedError: If conversion is not implemented.
        '''
        if self.unit == to_unit:
            return self
        if self.unit.named_unit is None:
            raise ValueError(
                f'Cannot convert quantity with unnamed units to: {to_unit}.')
        if self.unit.category != to_unit.category:
            raise ValueError(
                f'Incompatible unit categories: {self.unit.category} to {to_unit.category}.')
        new_value = convert(self.normal_value, self.unit.named_unit, to_unit) / self.value_base
        return Quantity(new_value, factory(to_unit))
