# Units Package API

A simple, intuitive Python package for working with physical units, quantities, and conversions.

## 🚀 Quick Start

```python
from units import unit, quantity, convert, NamedUnit

# Create units
speed_unit = unit('m/s')
length_unit = unit(NamedUnit.METER)

# Create quantities (values with units)
distance = quantity(100, NamedUnit.METER)
time = quantity(10, 's')

# Perform calculations
speed = distance / time
print(f"Speed: {speed}")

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
- **`NamedUnit`**: Enumeration of all supported named units

## ✨ Key Features

- **Simple API**: Intuitive factory functions and clear naming
- **Unit Arithmetic**: Add, subtract, multiply, divide quantities
- **Easy Conversions**: Convert between compatible units
- **Error Handling**: Clear error messages for invalid operations
- **Input**: Accepts strings, NamedUnit enums, or Unit objects

## ⚠️ Error Handling

The package provides clear error messages for common mistakes:

```python
# ❌ Adding incompatible units
try:
    result = quantity(5, 'm') + quantity(10, 's')
except ValueError as e:
    print(e)  # "Cannot add quantities with different units: m and s"

# ❌ Invalid conversions  
try:
    result = convert(5, NamedUnit.METER, NamedUnit.SECONDS)
except ValueError as e:
    print(e)  # "to_unit s is not a valid length unit"
```

## 🎮 Try It Out

Run the included examples:

```bash
python api_examples.py
```

This will show you comprehensive examples of all API features in action!
