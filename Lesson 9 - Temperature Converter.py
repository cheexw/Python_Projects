#Lesson 9 - Temperature Converter

temp = float(input("Please enter the temperature:"))
unit = input("Please enter the unit(Celcius C, Farenheit F):")

if unit == "C":
    temp = round(9*temp/5 +32)
    print(f"The temperature is {temp}F.")
elif unit == "F":
    temp = round((temp-32)*5/9)
    print(f"The temperature is {temp}C.")
else:
    print("invalid unit")