#Lesson 8 - Weight Converter

weight = float(input("Please enter your weight:"))
unit = input("Is your input value in unit kg or lb?")

if unit == "kg":
    weight *= 2.2
    new_unit = "lb"
elif unit == "lb":
    weight /= 2.2
    new_unit = "kg"
else:
    print("Invalid unit")
    exit()

print(f"Your weight is {round(weight,2)}{new_unit}.")