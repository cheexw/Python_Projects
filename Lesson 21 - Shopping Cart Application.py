#Lesson 21 - Shopping Cart Application

# An empty list
goods = []
prices = []

#Infinity loop
while True:
    good = input("Please enter your products:")
    #Stop the loop when "q" is inputted
    if good.lower() == "q":
        break

    price = float(input(f"Please enter the price of {good} (in RM):"))
    goods.append(good)
    prices.append(price)

print("Lists of the products:", goods)
print("Lists of the prices:", prices)

for index, good in enumerate(goods):
    print("Index:", index)
    print("Name of the product:", good)

for index, good in enumerate(goods):
    print(f"{index + 1}. {goods[index]}, Price: RM{prices[index]:.2f}")

total = sum(prices)
print(f"Total price is: RM{total:.2f}.")