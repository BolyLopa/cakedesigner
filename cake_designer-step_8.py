# === Stage 8: Поиск дубликатов ===
# Project: CakeDesigner
import re


def normalize_name(name: str) -> str:
    """Normalize a cake name for duplicate detection.
    Lowercases, strips accents, and collapses whitespace."""
    lowered = name.lower()
    lowered = re.sub(r"[^a-z0-9]+", " ", lowered, flags=re.UNICODE)
    return " ".join(lowered.split())


def normalize_diameter(diameter: float) -> str:
    """Normalize a diameter value, rounding to two decimals."""
    return f"{round(float(diameter), 2)}"


def normalize_filling(filling: str) -> str:
    """Normalize a filling value for comparison."""
    if filling is None:
        return ""
    return normalize_name(filling)


def normalize_price(price: float) -> str:
    """Normalize a price value, rounding to two decimals."""
    return f"{round(float(price), 2)}"


def normalize_fields(cake: dict) -> tuple:
    """Build a normalized tuple from a cake's fields.
    Accepts both tuple-based and dict-based cake representations."""
    if isinstance(cake, tuple):
        name, diameter, filling, price = cake
        return (
            normalize_name(name),
            normalize_diameter(diameter),
            normalize_filling(filling),
            normalize_price(price),
        )
    fields = {
        "name": cake.get("name"),
        "diameter": cake.get("diameter"),
        "filling": cake.get("filling"),
        "price": cake.get("price"),
    }
    return (
        normalize_name(fields["name"]),
        normalize_diameter(fields["diameter"]),
        normalize_filling(fields["filling"]),
        normalize_price(fields["price"]),
    )


def find_duplicates(cakes: list) -> list:
    """Find duplicate cakes among a list of cakes.
    Returns a list of groups, where each group contains the original
    cake objects that share identical normalized values.
    Both tuple-based and dict-based cake representations are supported."""
    groups = []
    seen = []
    for cake in cakes:
        signature = normalize_fields(cake)
        match = None
        for group in groups:
            if group[0] == signature:
                match = group
                break
        if match is not None:
            match.append(cake)
        else:
            groups.append([signature, cake])
    duplicates = [group[1:] for group in groups if len(group) > 1]
    return duplicates


def extract_duplicates(cakes: list) -> list:
    """Extract the original cake objects that are duplicates.
    Returns a flat list of cakes that have at least one duplicate."""
    return [cake for group in find_duplicates(cakes) for cake in group]
