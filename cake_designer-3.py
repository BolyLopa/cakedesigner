# === Stage 3: Хранилище в памяти ===
# Project: CakeDesigner
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Filling:
    name: str
    cost_per_kg: float


@dataclass
class Layer:
    diameter: float
    height: float
    filling: Filling
    price: float


@dataclass
class Cake:
    name: str
    diameter: float
    filling: Filling
    price: float


class InMemoryCakeStore:
    def __init__(self) -> None:
        self._cakes: Dict[str, Cake] = {}
        self._counter = 0

    def add(self, name: str, diameter: float, filling: Filling, price: float) -> str:
        self._counter += 1
        cake_id = f"CAKE-{self._counter:04d}"
        cake = Cake(name=name, diameter=diameter, filling=filling, price=price)
        self._cakes[cake_id] = cake
        return cake_id

    def get(self, cake_id: str) -> Optional[Cake]:
        return self._cakes.get(cake_id)

    def list(self) -> List[Cake]:
        return list(self._cakes.values())
