"""inventory_system

Small inventory manager refactored to avoid module-level globals and
to satisfy common static-analysis rules (flake8/pylint).

This module provides an Inventory class with load/save and basic
CRUD operations.
"""

from datetime import datetime
import json
from typing import Dict, List, Optional


class Inventory:
    """Simple inventory storage with JSON load/save.

    Attributes:
        _stock: mapping of item name to quantity.
    """

    def __init__(self, data: Optional[Dict[str, int]] = None) -> None:
        self._stock: Dict[str, int] = data or {}

    def add_item(
        self,
        item: str = "default",
        qty: int = 0,
        logs: Optional[List[str]] = None,
    ) -> None:
        """Add qty of item to inventory. Invalid types are ignored.

        Args:
            item: item name (str)
            qty: integer quantity to add
            logs: optional list to append a textual log entry
        """
        if logs is None:
            logs = []

        if not isinstance(item, str) or not isinstance(qty, int):
            return

        self._stock[item] = self._stock.get(item, 0) + qty
        logs.append(f"{datetime.now()}: Added {qty} of {item}")

    def remove_item(self, item: str, qty: int) -> None:
        """Remove qty of item from inventory; ignore if missing."""
        try:
            self._stock[item] -= qty
            if self._stock[item] <= 0:
                del self._stock[item]
        except KeyError:
            # Item not present — nothing to remove
            pass

    def get_qty(self, item: str) -> int:
        """Return quantity for item (0 if missing)."""
        return self._stock.get(item, 0)

    def load_data(self, file: str = "inventory.json") -> None:
        """Load inventory from a JSON file."""
        try:
            with open(file, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if isinstance(data, dict):
                # Coerce values to int where possible
                self._stock = {
                    k: int(v)
                    for k, v in data.items()
                }
            else:
                self._stock = {}
        except (FileNotFoundError, json.JSONDecodeError):
            self._stock = {}

    def save_data(self, file: str = "inventory.json") -> None:
        """Save inventory to a JSON file using UTF-8 encoding."""
        with open(file, "w", encoding="utf-8") as fh:
            json.dump(self._stock, fh, indent=4)

    def print_data(self) -> None:
        """Print a simple items report to stdout."""
        print("Items Report")
        for item, qty in self._stock.items():
            print(f"{item} -> {qty}")

    def check_low_items(self, threshold: int = 5) -> List[str]:
        """Return list of items whose qty is below threshold."""
        return [item for item, qty in self._stock.items() if qty < threshold]


def main() -> None:
    """Example usage: load inventory, mutate, print and save."""
    inv = Inventory()
    inv.load_data()
    inv.add_item("apple", 10)
    inv.add_item(123, "ten")  # Safely ignored
    inv.remove_item("apple", 3)
    inv.remove_item("orange", 1)  # Handled safely

    print(f"Apple stock: {inv.get_qty('apple')}")
    print(f"Low items: {inv.check_low_items()}")
    inv.save_data()


if __name__ == "__main__":
    main()
