# === Stage 6: Теги ===
# Project: CakeDesigner
from collections import defaultdict


class Tag:
    """A single tag attached to a cake.

    Attributes:
        name: the tag label (e.g. "birthday", "wedding").
        color: a short color hint used to render the tag later on.
    """

    def __init__(self, name, color="#888888"):
        self.name = name
        self.color = color

    def __str__(self):
        return self.name


class Cake:
    """A cake: layers, filling, size, price and a set of tags."""

    def __init__(self, name, diameter, filling, price):
        self.name = name
        self.diameter = diameter
        self.filling = filling
        self.price = price
        self.tags = set()

    def add_tag(self, name):
        """Add a tag to the cake (no duplicates)."""
        tag = Tag(name)
        self.tags.add(tag)

    def remove_tag(self, name):
        """Remove a tag from the cake if present."""
        self.tags.discard(name)

    def has_tag(self, name):
        """Return True when the cake carries the given tag."""
        return any(t.name == name for t in self.tags)

    def tag_names(self):
        """Return a list of all tag names on the cake."""
        return [t.name for t in self.tags]


def search_by_tag(cakes, name):
    """Return every cake that carries the given tag.

    Args:
        cakes: an iterable of Cake instances.
        name: the tag label to look for.

    Returns:
        A list of matching cakes, preserving first-seen order.
    """
    matches = []
    for cake in cakes:
        if cake.has_tag(name):
            matches.append(cake)
    return matches


def index_cakes_by_tag(cakes):
    """Build a lookup that maps each tag name to its cakes.

    The result is a dict of tag name -> list of Cake instances.
    """
    index = defaultdict(list)
    for cake in cakes:
        for tag in cake.tags:
            index[tag.name].append(cake)
    return index


def add_tags_to_cakes(cakes, names):
    """Attach a collection of tag names to every cake.

    Args:
        cakes: a list of Cake instances to be tagged.
        names: an iterable of tag label strings.
    """
    for cake in cakes:
        for name in names:
            cake.add_tag(name)


def remove_tags_from_cakes(cakes, names):
    """Strip a collection of tag names from every cake."""
    for cake in cakes:
        for name in names:
            cake.remove_tag(name)


if __name__ == "__main__":
    demo = [
        Cake("Birthday", 20, "chocolate", 1200),
        Cake("Wedding", 30, "vanilla", 5500),
        Cake("Birthday", 25, "strawberry", 2300),
    ]

    add_tags_to_cakes(demo, ["birthday", "chocolate"])
    add_tags_to_cakes(demo, ["wedding"])

    print("All tags in the shop:")
    for tag_name, matched in index_cakes_by_tag(demo).items():
        print(f"  {tag_name}: {len(matched)} cake(s)")

    print("Cakes tagged 'birthday':")
    for cake in search_by_tag(demo, "birthday"):
        print(f"  {cake.name} - {cake.price} rub")

    demo[0].remove_tag("chocolate")
    print("After removing 'chocolate' from 'Birthday':")
    print("  Tags:", demo[0].tag_names())
