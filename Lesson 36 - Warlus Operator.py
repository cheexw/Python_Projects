#Lesson 36 - Warlus Operator

#Denoted by :=

happy = True
print(happy)

print(happy := False)
#The function is same as declaring:
#happy = False
#print(happy)


#Simplify code
#Normal code
cart = []
while True:
    food = input("Please enter your food:")
    if food == ("quit"):
        break
    cart.append(food)
    print(f"Current:{cart}")

print(f"Final:{cart}")

#Simplify the code using Warlus operator
cart_2 = []
while (food_2 := input("Please enter your food:")) != "quit":
    cart_2.append(food_2)
    print(f"Current:{cart_2}")

print(f"Final:{cart_2}")
