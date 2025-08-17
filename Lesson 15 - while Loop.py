#Lesson 15 - While Loop

name = input("Please enter your name:")

if name == "":
    print("You didn't even enter your name!")
else:
    print(f"Welcome {name}")

#Example 1
while name == "":
    name = input("Please enter your name:")

print(f"Welcome {name}")


#Example 2
food = input("Please enter a food that you like:")
while food != "burger":
    print(f"The food you like is {food}")
    food = input("Please enter a food that you like:")

print("Goodbye!")


#Example 3
num = int(input("Please enter an integer between 1 and 10:"))


while num < 1 or num > 10:
    print(f"You entered {num}; INVALID NUMBER, ENTER AGAIN!!!")
    num = int(input("Please enter an integer between 1 and 10:"))

print(f"You entered {num}, THANKS FOR READING FOR INSTRUCTIONS!!!")


