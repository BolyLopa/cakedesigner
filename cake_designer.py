# === Stage 1: Каркас модуля ===
# Project: CakeDesigner
from dataclasses import dataclass, field


@dataclass
class Cake:
    name: str
    diameter: float
    filling: str
    price: float


def make_demo_cakes() -> list["Cake"]:
    return [
        Cake("Classic Vanilla", 20.0, "cream", 1200.0),
        Cake("Chocolate Deluxe", 24.0, "chocolate", 1850.0),
        Cake("Fruit Fantasy", 18.0, "berry", 1500.0),
    ]


def main() -> None:
    cakes = make_demo_cakes()
    total = 0.0
    for cake in cakes:
        total += cake.price
        print(f"{cake.name}: diameter {cake.diameter} cm, "
              f"filling {cake.filling}, price {cake.price}")
    print(f"Total for {len(cakes)} cakes: {total}")


if __name__ == "__main__":
    main()
