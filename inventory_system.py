"""
Inventory System – Static Code Analysis Lab 5
This program manages adding, removing, and saving inventory items.
It demonstrates static analysis and secure coding best practices.
"""

import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# Global dictionary for inventory data
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Add an item with a given quantity to the inventory."""
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning(
            "Invalid input types for add_item(): item=%s, qty=%s",
            item,
            qty,
        )
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %d of %s", qty, item)


def remove_item(item, qty):
    """Remove a given quantity of an item from the inventory."""
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
        logging.info("Removed %d of %s", qty, item)
    except KeyError:
        logging.error("Tried to remove a non-existing item: %s", item)
    except TypeError:
        logging.error("Invalid type for quantity in remove_item(): %s", qty)


def get_qty(item):
    """Return the quantity of a given item."""
    return stock_data.get(item, 0)


def load_data(file_path="inventory.json"):
    """Load inventory data from a JSON file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            stock_data.clear()
            stock_data.update(data)
        logging.info("Loaded data from %s", file_path)
    except FileNotFoundError:
        logging.warning(
            "File %s not found. Starting with empty inventory.",
            file_path,
        )
    except json.JSONDecodeError:
        logging.error("Invalid JSON format in %s", file_path)


def save_data(file_path="inventory.json"):
    """Save inventory data to a JSON file."""
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(stock_data, file, indent=2)
        logging.info("Data saved successfully to %s", file_path)
    except OSError as err:
        logging.error("Error saving data to %s: %s", file_path, err)


def print_data():
    """Print all inventory items and their quantities."""
    print("\nItems Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return items that are below the given threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main demonstration function for the inventory system."""
    add_item("apple", 10)
    add_item("banana", 3)
    add_item("orange", 7)

    remove_item("apple", 3)
    remove_item("orange", 1)

    print(f"Apple stock: {get_qty('apple')}")
    print("Low items:", check_low_items())

    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
