#Lesson 10 - Logical Operators

#and or not

temp = float(input("Please enter the temperature:"))

if temp >= 0 and temp <= 30:
    print("Suitable temperature")
else:
    print("The temperature is not suitable")

if temp < 0 or temp > 30:
    print("The temperature is not suitable")
else:
    print("Suitable temperature")

if not temp >= 0 or not temp <= 30:
    print("The temperature is not suitable.")
else:
    print("Suitable temperature.")
