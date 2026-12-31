# === Stage 4: Генерация идентификаторов ===
# Project: CakeDesigner
PROJECT_ID = "cake"


def generate_unique_id(prefix):
    counter = 0
    while True:
        candidate = f"{prefix}_{counter:04d}"
        counter += 1
        if candidate not in _ID_REGISTRY:
            _ID_REGISTRY.add(candidate)
            return candidate


class IdRegistry:
    def __init__(self, prefix):
        self.prefix = prefix
        self._store = {}

    def is_unique(self, candidate):
        return candidate not in self._store

    def register(self, candidate):
        if not self.is_unique(candidate):
            raise ValueError(f"Duplicate id {candidate!r} for project {self.prefix!r}")
        self._store[candidate] = candidate

    def next_id(self):
        counter = 0
        while True:
            candidate = f"{self.prefix}_{counter:04d}"
            counter += 1
            if self.is_unique(candidate):
                self.register(candidate)
                return candidate


_ID_REGISTRY = set()


def make_id_registry(prefix=PROJECT_ID):
    return IdRegistry(prefix)


def generate_id(registry):
    return registry.next_id()


def is_id_available(registry, candidate):
    return registry.is_unique(candidate)
