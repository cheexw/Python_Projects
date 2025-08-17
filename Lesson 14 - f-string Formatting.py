# Lesson 14 - f-string Formatting

price_1 = 3.329
price_2 = -77
price_3 = 15.11

#To change the number of decimal places
print(f"The price of 1 is {price_1:.2f}\n"
      f"The price of 2 is {price_2:.2f}\n"
      f"The price of 3 is {price_3:.2f}")

print(" ")

#To add positive/negative symbol
print(f"The price of 1 is {price_1:+.2f}\n"
      f"The price of 2 is {price_2:+.2f}\n"
      f"The price of 3 is {price_3:+.2f}")

print(" ")

#To align < > ^ (Default >)
print(f"The price of 1 is {price_1:10.2f}\n"
      f"The price of 2 is {price_2:10.2f}\n"
      f"The price of 3 is {price_3:10.2f}")

print(" ")

print(f"The price of 1 is {price_1:<10.2f}\n"
      f"The price of 2 is {price_2:<10.2f}\n"
      f"The price of 3 is {price_3:<10.2f}")

print(" ")

print(f"The price of 1 is {price_1:>10.2f}\n"
      f"The price of 2 is {price_2:>10.2f}\n"
      f"The price of 3 is {price_3:>10.2f}")

print(" ")

# ^ = Middle
print(f"The price of 1 is {price_1:^10.2f}\n"
      f"The price of 2 is {price_2:^10.2f}\n"
      f"The price of 3 is {price_3:^10.2f}")

print(" ")

#To mix different symbols
print(f"The price of 1 is {price_1:<+.2f}\n"
      f"The price of 2 is {price_2:<+.2f}\n"
      f"The price of 3 is {price_3:<+.2f}")



