"""Manage a food delivery queue and back up its orders."""

import json
from datetime import datetime

orders = {}
menu = {}
VALID_STATUSES = ["placed", "cooking", "out_for_delivery", "delivered"]


def create_order(customer, items, order_history=None):
    """Add an order with a customer name and items from the menu."""
    items = list(items)
    if not customer.strip() or not items:
        raise ValueError("Enter a customer name and at least one item.")
    for item in items:
        if item not in menu:
            raise ValueError(f"Item not on the menu: {item}")
    total = sum(menu[item] for item in items)
    order_id = max(orders, default=0) + 1
    orders[order_id] = {
        "customer": customer,
        "items": items,
        "total": total,
        "status": "placed",
    }
    if order_history is not None:
        order_history.append(order_id)
    return order_id


def update_order_status(order_id, status):
    """Update an existing order and return whether it changed."""
    if order_id not in orders or status not in VALID_STATUSES:
        return False
    orders[order_id]["status"] = status
    return True


def read_menu_config(file="menu.json"):
    """Load menu prices or use the default menu if the file cannot be read."""
    try:
        with open(file, encoding="utf-8") as config:
            prices = json.load(config)
        if not isinstance(prices, dict):
            raise ValueError("Menu prices must be a JSON object.")
    except (OSError, ValueError):
        prices = {"pizza": 250, "burger": 150, "fries": 90, "coke": 40}
    menu.clear()
    menu.update(prices)


def daily_revenue():
    """Return the total value of delivered orders."""
    revenue = 0
    for order in orders.values():
        if order["status"] == "delivered":
            revenue += order["total"]
    return revenue


def backup_orders(file="orders.json"):
    """Save orders to a JSON file."""
    with open(file, "w", encoding="utf-8") as backup:
        json.dump(orders, backup)


def restore_orders(file="orders.json"):
    """Load orders from a JSON file and restore integer order IDs."""
    with open(file, encoding="utf-8") as backup:
        saved_orders = json.load(backup)
    restored_orders = {
        int(order_id): order for order_id, order in saved_orders.items()
    }
    orders.clear()
    orders.update(restored_orders)


def print_queue():
    """Print the current orders and their status."""
    print(f"Order queue at {datetime.now()}")
    for order_id, order in orders.items():
        print(order_id, order["customer"], order["status"], order["total"])


def main():
    """Run the sample order queue."""
    read_menu_config()
    asha_order = create_order("Asha", ["pizza", "coke"])
    ravi_order = create_order("Ravi", ["burger", "fries"])
    update_order_status(asha_order, "delivered")
    update_order_status(ravi_order, "cooking")
    print("Revenue today:", daily_revenue())
    backup_orders()
    restore_orders()
    print_queue()


if __name__ == "__main__":
    main()
