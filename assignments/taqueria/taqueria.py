def main():
    menu = {
    "Baja Taco": 4.00,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
    total = 0.00
    while True:
        try:
            prompt = input("Item: ").strip().title()
            if prompt in menu:
                price = menu.get(prompt)
                total += price
                print(f"Total: ${total:.2f}")
        except EOFError:
            print()
            return

main()