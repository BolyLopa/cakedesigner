# === Stage 10: Просмотр истории ===
# Project: CakeDesigner
from __future__ import annotations


def format_cake_record(record: dict) -> str:
    """Render a single 'cake' record in a compact one-line view."""
    name = record.get("name", "unnamed cake")
    diameter = record.get("diameter")
    filling = record.get("filling", "none")
    price = record.get("price", 0)
    parts = [f"Cake: {name}"]
    if diameter is not None:
        parts.append(f"({diameter} cm)")
    parts.append(f"fill: {filling}")
    parts.append(f"price: {price}")
    return " | ".join(parts)


def format_cake_records(records: list) -> str:
    """Render a list of cake records, one compact line each."""
    if not records:
        return "No cakes recorded."
    lines = [format_cake_record(record) for record in records]
    return "\n".join(lines)
