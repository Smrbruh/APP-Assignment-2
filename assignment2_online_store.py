import json
from pathlib import Path

ORDERS_FILE = Path("records.txt")
PROMOTIONS_FILE = Path("promotions.txt")
SAVED_ORDERS_FILE = Path("records.json")
VISITOR_FILE = Path("username.json")
CURRENCY = "KZT"

def create_example_files():
    if not ORDERS_FILE.exists():
        example_orders = ("Amina;electronics;completed;15000;ORD-101\n"
            "Daniyar;books;cancelled;4500;ORD-102\n"
            "Mira;home;processing;8200;ORD-103\n")
        ORDERS_FILE.write_text(example_orders, encoding="utf-8")
    if not PROMOTIONS_FILE.exists():
        example_promotions = ("Weekend promotion;online;active;12;PROMO-201\n"
            "Winter sale;seasonal;planned;8;PROMO-202\n")
        PROMOTIONS_FILE.write_text(example_promotions, encoding="utf-8")

def show_entire_file(filename):
    print(f"\nOnline store orders: complete file")
    with open(filename, "r", encoding="utf-8") as file:
        contents = file.read()
    print(contents.rstrip())

def show_file_one_line_at_a_time(filename):
    print("\nOnline store orders: one line at a time")
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            print(f"{line_number}. {line.rstrip()}")

def turn_lines_into_orders(lines):
    orders = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        name, category, status, value, code = line.split(";")
        order = {
            "name": name,
            "category": category,
            "status": status,
            "value": float(value),
            "code": code,
        }
        orders.append(order)
    return orders

def read_orders(filename):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    print("\nreadlines() result:")
    print(lines)
    return turn_lines_into_orders(lines)

def search_orders(filename):
    search_text = input("\nSearch for a name, category, status, or code: ").strip()
    if not search_text:
        print("Please type something to search for.")
        return
    matches = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if search_text.lower() in line.lower():
                matches.append(line.strip())
    if matches:
        for match in matches:
            print(match)
    else:
        print("No matching orders were found.")

def get_order_numbers(orders):
    if not orders:
        return None
    values = [order["value"] for order in orders]
    return len(values), sum(values), min(values), max(values)

def save_text_summary(orders):
    numbers = get_order_numbers(orders)
    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write("Topic: Online store orders\n")
        file.write(f"Currency: {CURRENCY}\n")
        if numbers is None:
            file.write("There are no orders yet.\n")
        else:
            order_count, total, smallest, largest = numbers
            file.write(f"Number of orders: {order_count}\n")
            file.write(f"Total value: {total:g} {CURRENCY}\n")
            file.write(f"Smallest order: {smallest:g} {CURRENCY}\n")
            file.write(f"Largest order: {largest:g} {CURRENCY}\n")
    print("\nA summary was saved in summary.txt")

def ask_for_order_value():
    while True:
        answer = input("Order value in KZT (or q to cancel): ").strip()
        if answer.lower() == "q":
            return None
        try:
            value = float(answer)
        except ValueError:
            print("That is not a number. Try something like 0 or 1200.")
            continue
        if value < 0:
            print("An order value cannot be below zero.")
            continue
        return value

def add_order(filename):
    print("\nEnter the new order details. Type q for the value to cancel.")
    name = input("Customer name: ").strip()
    category = input("Category: ").strip()
    status = input("Status: ").strip()
    value = ask_for_order_value()
    if value is None:
        print("Order cancelled. The file was not changed.")
        return False
    code = input("Order code: ").strip()
    new_line = f"{name};{category};{status};{value:g};{code}"
    old_text = filename.read_text(encoding="utf-8")
    if old_text and not old_text.endswith("\n"):
        new_line = "\n" + new_line
    with open(filename, "a", encoding="utf-8") as file:
        file.write(new_line + "\n")
    print("Order added. Opening the file with mode 'w' would replace its contents.")
    return True

def calculate_average(total, number_of_orders):
    try:
        return total / number_of_orders
    except ZeroDivisionError:
        print("There is no average when the number of orders is zero.")
        return None

def describe_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            contents = file.read()
    except FileNotFoundError:
        print(f"I could not find {filename}.")
        return
    nonempty_lines = [line for line in contents.splitlines() if line.strip()]
    word_count = len(contents.split())
    print(f"{filename}: {len(nonempty_lines)} nonempty lines and {word_count} words")

def save_orders_as_json(orders):
    with open(SAVED_ORDERS_FILE, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=2)
    print("Orders were saved in records.json")

def load_orders_from_json():
    try:
        with open(SAVED_ORDERS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def greet_visitor():
    try:
        with open(VISITOR_FILE, "r", encoding="utf-8") as file:
            visitor = json.load(file)
    except FileNotFoundError:
        name = input("Welcome! What is your name? ").strip()
        while not name:
            name = input("Please enter at least one letter for your name: ").strip()
        with open(VISITOR_FILE, "w", encoding="utf-8") as file:
            json.dump({"name": name}, file, indent=2)
        print(f"Nice to meet you, {name}!")
    else:
        print(f"Welcome back, {visitor['name']}!")

def show_order_summary(orders):
    numbers = get_order_numbers(orders)
    if numbers is None:
        print("There are no orders to summarize yet.")
        return
    order_count, total, smallest, largest = numbers
    average_value = calculate_average(total, order_count)
    print(f"Number of orders: {order_count}")
    print(f"Total value: {total:g} {CURRENCY}")
    print(f"Smallest order: {smallest:g} {CURRENCY}")
    print(f"Largest order: {largest:g} {CURRENCY}")
    print(f"Average order: {average_value:g} {CURRENCY}")

def main():
    create_example_files()
    show_entire_file(ORDERS_FILE)
    show_file_one_line_at_a_time(ORDERS_FILE)
    orders = read_orders(ORDERS_FILE)
    search_orders(ORDERS_FILE)
    save_text_summary(orders)
    if add_order(ORDERS_FILE):
        orders = read_orders(ORDERS_FILE)
    save_orders_as_json(orders)
    print("\nAverage examples:")
    print("Three orders:", calculate_average(300, 3))
    print("No orders:", calculate_average(300, 0))
    print("\nFile summaries:")
    for filename in (ORDERS_FILE, PROMOTIONS_FILE, Path("missing.txt")):
        describe_file(filename)
    restored_orders = load_orders_from_json()
    print("\nOrders loaded from JSON:")
    print(restored_orders)
    if restored_orders:
        restored_total = sum(order["value"] for order in restored_orders)
        print(f"Loaded {len(restored_orders)} orders worth {restored_total:g} {CURRENCY} in total.")
    greet_visitor()
    print("\nFinal order summary:")
    show_order_summary(load_orders_from_json())

if __name__ == "__main__":
    main()
