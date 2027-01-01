# === Stage 7: Быстрые фильтры ===
# Project: CakeDesigner
from datetime import datetime, date


def parse_record(line):
    name, diameter, filling, price = line.split("|")
    return {
        "name": name.strip(),
        "diameter": int(diameter),
        "filling": filling.strip(),
        "price": float(price),
    }


def record_today(records, today=None):
    today = today or date.today()
    out = []
    for rec in records:
        if rec.get("date") and rec["date"] == today:
            out.append(rec)
    return out


def record_this_week(records, today=None):
    today = today or date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = today + timedelta(days=6 - today.weekday())
    out = []
    for rec in records:
        if rec.get("date") and week_start <= rec["date"] <= week_end:
            out.append(rec)
    return out


def record_expired(records, today=None):
    today = today or date.today()
    out = []
    for rec in records:
        if rec.get("date") and rec["date"] < today:
            out.append(rec)
    return out


def apply_filters(records, today=None):
    result = {
        "today": record_today(records, today),
        "this_week": record_this_week(records, today),
        "expired": record_expired(records, today),
    }
    return result


if __name__ == "__main__":
    sample = [
        "Birthday|20|chocolate|3500|2024-06-01",
        "Wedding|40|vanilla|12000|2024-06-05",
        "Anniversary|30|strawberry|7500|2024-05-20",
    ]
    parsed = [parse_record(line) for line in sample]
    for key, items in apply_filters(parsed).items():
        print(key, [r["name"] for r in items])
