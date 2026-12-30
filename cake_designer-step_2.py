# === Stage 2: Проверка полей ===
# Project: CakeDesigner
import re


class CakeValidationError(Exception):
    """Raised when a cake field fails validation."""


def normalize_cake_name(raw):
    """Normalize a cake name: strip, collapse spaces, title-case."""
    cleaned = re.sub(r"\s+", " ", raw.strip()).strip()
    if not cleaned:
        return ""
    return cleaned.title()


def normalize_filling(raw):
    """Normalize a filling description: strip and collapse spaces."""
    cleaned = re.sub(r"\s+", " ", raw.strip()).strip()
    return cleaned.lower()


def normalize_diameter(raw):
    """Normalize a diameter value to a float (cm)."""
    cleaned = raw.strip()
    return float(cleaned)


def validate_cake_fields(name, diameter, filling, price):
    """Validate cake fields and return normalized values.

    Raises CakeValidationError with a clear message on any problem.
    """
    errors = []

    name = normalize_cake_name(name)
    if not name:
        errors.append("Name must not be empty.")

    try:
        diameter = normalize_diameter(diameter)
    except (TypeError, ValueError):
        errors.append("Diameter must be a number.")
    else:
        if diameter <= 0:
            errors.append("Diameter must be greater than zero.")
        elif diameter > 200:
            errors.append("Diameter is unrealistically large.")

    filling = normalize_filling(filling)
    if not filling:
        errors.append("Filling must not be empty.")

    try:
        price = float(price)
    except (TypeError, ValueError):
        errors.append("Price must be a number.")
    else:
        if price < 0:
            errors.append("Price cannot be negative.")

    if errors:
        raise CakeValidationError("; ".join(errors))

    return name, diameter, filling, price
