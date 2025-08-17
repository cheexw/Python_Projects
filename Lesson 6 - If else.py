# Lesson 6 - If else

# Boolean
for_sale = False

if for_sale:
    print("This item is available.")
else:
    print("This item is not available.")


# If else
age = int(input("Please enter your age."))

if age >= 18:
    print("You can register.")
else:
    print("Only individuals more than or equal to 18 years old can register.")


#elif = short form of else if
age = int(input("Please enter your age."))

if age>= 100:
    print("You are overaged, unable to register.")
elif age >= 18:
    print("You can register.")
elif age < 0:
    print("Incorrect age.")
else:
    print("Only individuals more than or equal to 18 years old can register.")
