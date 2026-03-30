import copy

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

categories = ["Starters", "Mains", "Desserts"]

for category in categories:
    print(f"\n===== {category} =====")
    for item_name, details in menu.items():
        if details["category"] == category:
            availability = "[Available]" if details["available"] else "[Unavailable]"
            print(f"{item_name:<16} ₹{details['price']:.2f}   {availability}")

print(f"\nTotal number of items on the menu: {len(menu)}")
print(f"Total number of available items: {sum(1 for details in menu.values() if details['available'])}")
most_expensive_item, most_expensive_details = max(menu.items(), key=lambda item: item[1]['price'])
print(f"Most expensive item: {most_expensive_item} (₹{most_expensive_details['price']:.2f})")
under_150_items = [(name, details['price']) for name, details in menu.items() if details['price'] < 150]

print("Items priced under ₹150:")
for name, price in under_150_items:
    print(f"- {name} : ₹{price:.2f}")
    #######task2###

cart = []

def print_cart(cart):
    if not cart:
        print("\nCurrent cart is empty.\n")
        return
    print("\nCurrent cart:")
    for entry in cart:
        item_total = entry["quantity"] * entry["price"]
        print(f"{entry['item']:<16} x{entry['quantity']}   ₹{item_total:.2f}")
    print()


def add_to_cart(cart, item_name, quantity):
    if item_name not in menu:
        print(f"Cannot add '{item_name}': item does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"Cannot add '{item_name}': item is currently unavailable.")
        return
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f"Updated '{item_name}' quantity to {entry['quantity']}.")
            return
    cart.append({"item": item_name, "quantity": quantity, "price": menu[item_name]["price"]})
    print(f"Added '{item_name}' x{quantity} to the cart.")


def remove_from_cart(cart, item_name):
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"Removed '{item_name}' from the cart.")
            return
    print(f"Cannot remove '{item_name}': item is not in the cart.")


def update_cart_quantity(cart, item_name, quantity):
    for entry in cart:
        if entry["item"] == item_name:
            if quantity <= 0:
                cart.remove(entry)
                print(f"Removed '{item_name}' from the cart because quantity was set to {quantity}.")
            else:
                entry["quantity"] = quantity
                print(f"Updated '{item_name}' quantity to {quantity}.")
            return
    print(f"Cannot update '{item_name}': item is not in the cart.")

print("\n--- Cart Operations ---")
add_to_cart(cart, "Paneer Tikka", 2)
print_cart(cart)
add_to_cart(cart, "Gulab Jamun", 1)
print_cart(cart)
add_to_cart(cart, "Paneer Tikka", 1)
print_cart(cart)
add_to_cart(cart, "Mystery Burger", 1)
print_cart(cart)
add_to_cart(cart, "Chicken Wings", 1)
print_cart(cart)
remove_from_cart(cart, "Gulab Jamun")
print_cart(cart)

subtotal = sum(entry["quantity"] * entry["price"] for entry in cart)
gst = round(subtotal * 0.05, 2)
total_payable = round(subtotal + gst, 2)

print("========== Order Summary ==========\n")
for entry in cart:
    item_total = entry["quantity"] * entry["price"]
    print(f"{entry['item']:<16} x{entry['quantity']}   ₹{item_total:.2f}")
print("------------------------------------")
print(f"Subtotal:                ₹{subtotal:.2f}")
print(f"GST (5%):                ₹{gst:.2f}")
print(f"Total Payable:           ₹{total_payable:.2f}")
print("====================================")

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

inventory_backup = copy.deepcopy(inventory)

print("\n--- Inventory Deep Copy Test ---")
inventory["Paneer Tikka"]["stock"] = 7
print(f"Modified inventory Paneer Tikka stock: {inventory['Paneer Tikka']['stock']}")
print(f"Backup inventory Paneer Tikka stock:   {inventory_backup['Paneer Tikka']['stock']}")

inventory = copy.deepcopy(inventory_backup)
print("Inventory restored from backup.")

print("\n--- Order Fulfillment ---")
for entry in cart:
    item_name = entry["item"]
    ordered_qty = entry["quantity"]
    if item_name not in inventory:
        print(f"Warning: '{item_name}' is not tracked in inventory.")
        continue
    available_stock = inventory[item_name]["stock"]
    if available_stock <= 0:
        print(f"Warning: '{item_name}' is out of stock and cannot be fulfilled.")
        continue
    deduction = min(ordered_qty, available_stock)
    inventory[item_name]["stock"] -= deduction
    if deduction < ordered_qty:
        print(f"Warning: Only {deduction} of '{item_name}' could be fulfilled; stock insufficient.")
    else:
        print(f"Fulfilled {deduction} of '{item_name}'.")

print("\n--- Reorder Alerts ---")
for item_name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"⚠ Reorder Alert: {item_name} — Only {details['stock']} unit(s) left (reorder level: {details['reorder_level']})")

print("\nFinal inventory:")
for item_name, details in inventory.items():
    print(f"{item_name:<16} stock={details['stock']}")

print("\nInventory backup (unchanged):")
for item_name, details in inventory_backup.items():
    print(f"{item_name:<16} stock={details['stock']}")

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

print("\n--- Daily Sales Log Analysis ---")

def revenue_per_day(log):
    return {date: sum(order["total"] for order in orders) for date, orders in log.items()}

revenue_by_day = revenue_per_day(sales_log)
for date, revenue in revenue_by_day.items():
    print(f"{date}: ₹{revenue:.2f}")

best_day = max(revenue_by_day.items(), key=lambda item: item[1])
print(f"Best-selling day: {best_day[0]} (₹{best_day[1]:.2f})")

item_order_count = {}
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_order_count[item] = item_order_count.get(item, 0) + 1
most_ordered_item = max(item_order_count.items(), key=lambda item: item[1])
print(f"Most ordered item: {most_ordered_item[0]} ({most_ordered_item[1]} orders)")

sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

print("\n--- Updated Daily Revenue ---")
revenue_by_day = revenue_per_day(sales_log)
for date, revenue in revenue_by_day.items():
    print(f"{date}: ₹{revenue:.2f}")

best_day = max(revenue_by_day.items(), key=lambda item: item[1])
print(f"Best-selling day: {best_day[0]} (₹{best_day[1]:.2f})")

print("\n--- All Orders ---")
all_orders = []
for date, orders in sales_log.items():
    for order in orders:
        all_orders.append((date, order["order_id"], order["items"], order["total"]))

for index, (date, order_id, items, total) in enumerate(all_orders, start=1):
    item_list = ", ".join(items)
    print(f"{index}.  [{date}] Order #{order_id}  — ₹{total:.2f} — Items: {item_list}")
