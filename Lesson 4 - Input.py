#Lesson 4 - Input

name = input("please type your name:")
print(f"Your name is {name}")

#Practice 1 - Word filling game
adj_1 = input("Please type the first adjective:")
noun = input("Please type a noun:")
adj_2 = input("Please type the second adjective:")
verb = input("Please type a verb:")
adj_3 = input("please type the third adjective:")

print(f"Today I went to a/an {adj_1} zoo, I saw a {noun} at the exhibition, this {noun} is very {adj_2}, it was {verb}ing, I felt very {adj_3}")


#Practice 2 - Calculate the area of a rectangle
length = float(input("Please enter the length of the rectangle (in cm):"))
width = float(input("Please enter the width of the rectangle (in cm):"))

area = length * width
print(f"the area is {area} cm^2")


#Practice 3 - Shopping cart application
item = input("What item do you want to buy?")
price = float(input("How much is the price (RM)?"))
quantity = int(input("What is the quantity?"))

total = price * quantity
print(f"You bought {quantity} {item}(s), the total price is RM {total}.")