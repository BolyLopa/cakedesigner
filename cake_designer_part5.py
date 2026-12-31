# === Stage 5: Поиск по нескольким словам ===
# Project: CakeDesigner
from typing import Iterable, List, Set


class CakeQueryError(ValueError):
    """Raised when a cake search query is malformed."""


def _tokenize(query: str) -> List[str]:
    query = query.strip()
    if not query:
        return []
    tokens = query.split()
    return [token for token in tokens if token != ""]


def _parse_query(query: str) -> List[str]:
    tokens = _tokenize(query)
    if not tokens:
        raise CakeQueryError("query is empty")
    required: Set[str] = set()
    excluded: Set[str] = set()
    for token in tokens:
        if token.startswith("-"):
            word = token[1:]
            if not word:
                raise CakeQueryError(f"invalid exclusion token: '{token}'")
            excluded.add(word)
        else:
            required.add(token)
    return list(required), list(excluded)


def search_cakes(cakes: Iterable["Cake"], query: str) -> List["Cake"]:
    required, excluded = _parse_query(query)
    if not required:
        raise CakeQueryError("query must contain at least one search word")
    haystack: Set[str] = set()
    for cake in cakes:
        haystack.add(cake.name)
        haystack.add(cake.filling)
        haystack.add(cake.diameter)
    results: List["Cake"] = []
    for cake in cakes:
        words = set(haystack)
        if required.issubset(words) and not (excluded & words):
            results.append(cake)
    return results
