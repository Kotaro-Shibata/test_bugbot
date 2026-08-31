def calculate_total(items: list[dict]) -> float:
    total = 0.0
    for item in items:
        total += item.get("price", 0.0)
    return total
