# === Stage 11: Общая сводка ===
# Project: CakeDesigner
from collections import Counter


def summarize_cakes(cakes):
    """Return a summary report for a collection of cake records."""
    if not cakes:
        return {"count": 0, "diameter_distribution": {}, "latest": []}

    count = len(cakes)
    diameter_distribution = Counter(cake["diameter"] for cake in cakes)
    latest = sorted(cakes, key=lambda cake: cake["name"])[-1:]
    return {
        "count": count,
        "diameter_distribution": dict(diameter_distribution),
        "latest": latest,
    }


def format_diameter_distribution(diameter_distribution):
    """Render the diameter distribution as a readable text report."""
    if not diameter_distribution:
        return "No cakes recorded yet."
    lines = []
    for diameter in sorted(diameter_distribution):
        quantity = diameter_distribution[diameter]
        lines.append(f"  Diameter {diameter} cm: {quantity} cake(s)")
    return "\n".join(lines)


def print_cake_summary(cakes):
    """Print a formatted summary for the given cake records."""
    report = summarize_cakes(cakes)
    print("Cake Summary")
    print("=" * 30)
    print(f"Total cakes: {report['count']}")
    print("Distribution by diameter:")
    print(format_diameter_distribution(report["diameter_distribution"]))
    if report["latest"]:
        print("Latest cake record:")
        for cake in report["latest"]:
            print(f"  - {cake['name']} (diameter {cake['diameter']} cm)")
    else:
        print("No latest cake record.")
