UNIT_FACTORS = {
    "length": {
        "m": 1.0,
        "meter": 1.0,
        "meters": 1.0,
        "cm": 0.01,
        "centimeter": 0.01,
        "centimeters": 0.01,
        "ft": 0.3048,
        "foot": 0.3048,
        "feet": 0.3048,
        "in": 0.0254,
        "inch": 0.0254,
        "inches": 0.0254,
    },
    "mass": {
        "kg": 1.0,
        "kilogram": 1.0,
        "kilograms": 1.0,
        "g": 0.001,
        "gram": 0.001,
        "grams": 0.001,
        "lb": 0.45359237,
        "lbs": 0.45359237,
        "pound": 0.45359237,
        "pounds": 0.45359237,
        "oz": 0.028349523125,
        "ounce": 0.028349523125,
        "ounces": 0.028349523125,
    },
}


class UnitConversionError(ValueError):
    """Raised when a conversion cannot be completed."""


def find_unit(unit):
    normalized_unit = unit.strip().lower()

    for unit_type, factors in UNIT_FACTORS.items():
        if normalized_unit in factors:
            return unit_type, factors[normalized_unit]

    raise UnitConversionError(f"Unknown unit: {unit}")


def convert(value, from_unit, to_unit):
    from_unit_type, from_factor = find_unit(from_unit)
    to_unit_type, to_factor = find_unit(to_unit)

    if from_unit_type != to_unit_type:
        raise UnitConversionError(
            f"Cannot convert {from_unit_type} to {to_unit_type}."
        )

    return value * from_factor / to_factor
