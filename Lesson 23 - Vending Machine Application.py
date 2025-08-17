menu = {
    "royal_popcorn": 20.90,
    "hotdog": 8.90,
    "nugget_6pcs": 9.90,
    "soft drinks": 5.90,
    "instant_noodles": 7.90
}

print("Menu")
print(" ")

for item, price in menu.items():
    print(f"{item}: {price} ")

cart = []
total = 0

while True:
    food = input("Please enter any items on the menu (input q to stop):")
    if food.lower() == "q":
        break
    elif menu.get(food) is None:
        print("Invalid item")
    else:
        cart.append(food)
        total += menu.get(food)
        print(f"Cart: {cart}")

print(f"Total: RM{total}")

