# Units Package API

A simple, intuitive Python package for working with physical units, quantities, and conversions.

## 🚀 Quick Start

```python
from units import unit, quantity, convert, NamedUnit, Quantity

# Create units
speed_unit = unit('m/s')
length_unit = unit(NamedUnit.METER)

# Create quantities (values with units)
distance = quantity(100, NamedUnit.METER)
time = quantity(10, 's')

# Perform calculations
speed = distance / time
print(f"Speed: {speed.value} {speed.unit.unit_string}")

# Use value_base for custom scaling (e.g., thousands, millions)
population = Quantity(250, unit('people'), value_base=1000)  # 250k people
print(f"{population.normal_value} people")  # 250000.0 people

# Convert between units
feet = convert(5, NamedUnit.METER, NamedUnit.FOOT)
print(f"5 meters = {feet:.2f} feet")
```

## Core Components

### Creating Units

```python
from units import unit, NamedUnit

# From string abbreviations
speed_unit = unit('m/s')
area_unit = unit('m*m')
acceleration_unit = unit('m/s*s')

# From NamedUnit enum (recommended for supported units)
length_unit = unit(NamedUnit.METER)
time_unit = unit(NamedUnit.SECONDS)
```

### Creating Quantities

```python
from units import quantity, NamedUnit

# Using the quantity() factory function
distance = quantity(100, NamedUnit.METER)
time = quantity(10, 's')
force = quantity(500, 'kg*m/s*s')

# Quantities support arithmetic operations
speed = distance / time
kinetic_energy = quantity(0.5, '') * mass * speed ** 2

# Reverse arithmetic operations work too
result = 5 + distance  # Add scalar to quantity
result = 100 / time    # Divide scalar by quantity

# Power operations support negative integers
frequency = time ** -1  # 1/s (Hertz)
```

### Unit Conversions

```python
from units import convert, NamedUnit

# Method 1: Using the convert() function
feet_value = convert(5, NamedUnit.METER, NamedUnit.FOOT)
miles_value = convert(1, 'km', 'mi')

# Method 2: Using Quantity.convert() method
distance_m = quantity(100, NamedUnit.METER)
distance_ft = distance_m.convert(NamedUnit.FOOT)
```

## Supported Unit Types
This list will be expanded over time.

### ⏱️ Time Units
- `SECONDS` (s)
- `MINUTES` (min)  
- `HOURS` (h)
- `DAYS` (d)

### 📐 Length Units
- `MILLIMETER` (mm), `CENTIMETER` (cm), `METER` (m), `KILOMETER` (km)
- `INCH` (in), `FOOT` (ft), `YARD` (yd), `MILE` (mi)

### 📐² Area Units
- `SQUARE_METER` (m*m), `SQUARE_FOOT` (ft*ft), `ACRE` (ac), etc.

### 📐³ Volume Units
- `CUBIC_METER` (m*m*m), `LITER` (L), `GALLON` (gal), `ACRE_FOOT` (ac*ft), etc.

### Custom Base Values (value_base)

Express quantities in custom base values like thousands, millions, etc. This is useful for financial data, population statistics, and other large-scale measurements.

```python
from units import Quantity, unit

# Express population in thousands
population = Quantity(250, unit('people'), value_base=1000)  # 250k people
print(f"Population: {population.value}k = {population.normal_value} people")

# Express revenue in millions
revenue = Quantity(5.2, unit('USD'), value_base=1_000_000)  # 5.2M USD
print(f"Revenue: ${revenue.value}M = ${revenue.normal_value:,.0f}")

# Arithmetic operations preserve value_base when units don't change
new_pop = population + Quantity(50, unit('people'), value_base=1000)  # +50k
print(f"New population: {new_pop.value}k people")  # 300k people
```

## 🔧 API Reference

### Factory Functions

```python
unit(unit_spec: str | NamedUnit) -> Unit
```
Create a Unit from string abbreviation or NamedUnit enum.

```python
quantity(value: float, unit_spec: str | NamedUnit | Unit) -> Quantity
```
Create a Quantity with a value and units.

### Conversion Function

```python
convert(value: float, from_unit: str | NamedUnit, to_unit: str | NamedUnit) -> float
```
Convert a value between compatible units.

### Core Classes

- **`Unit`**: Represents a unit (e.g., meters, kg*m/s²)
- **`Quantity`**: A value with units that supports arithmetic operations
  - Supports `value_base` parameter for custom base values (thousands, millions, etc.)
  - Preserves `value_base` when units don't change (addition, subtraction, scalar operations)
- **`NamedUnit`**: Enumeration of all supported named units

## ✨ Key Features

- **Simple API**: Intuitive factory functions and clear naming
- **Unit Arithmetic**: Add, subtract, multiply, divide quantities
  - Reverse operations: `5 + quantity`, `100 / quantity`
  - Power operations with negative integers: `quantity ** -1`
  - Units cancel properly: `km / km` → dimensionless
- **Easy Conversions**: Convert between compatible units
- **Custom Scaling**: Use `value_base` for thousands, millions, etc.
- **Error Handling**: Clear error messages for invalid operations
- **Flexible Input**: Accepts strings, NamedUnit enums, or Unit objects

## ⚠️ Error Handling

The package provides clear error messages for common mistakes:

```python
# ❌ Adding incompatible units
try:
    result = quantity(5, 'm') + quantity(10, 's')
except ValueError as e:
    print(e)  # "Cannot add quantities with incompatible units: m and s."

# ❌ Invalid conversions
try:
    result = convert(5, NamedUnit.METER, NamedUnit.SECONDS)
except ValueError as e:
    print(e)  # "Incompatible unit categories: Category.LENGTH to Category.TIME."
```

## 🎮 Try It Out

Run the included examples:

```bash
python api_examples.py
```

This will show you comprehensive examples of all API features in action!
