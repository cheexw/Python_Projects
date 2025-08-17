# Lesson 16 - Compound Interest Calculator

# Total amount = P * ((1 + rate) ** time)

principle = 0
while principle <= 0:
    principle = float(input("Please enter the principal (in RM):"))
    if principle <= 0:
        print("Principal cannot be less than or equal to 0.")

rate = 0
while rate <= 0:
    rate = float(input("Please enter the rate (in %):"))
    if rate <= 0:
        print("Rate cannot be less than or equal to 0.")

time = 0
while time <= 0:
    time = float(input("Please enter the time (in years)"))
    if time <= 0:
        print("Time cannot be less than or equal to 0.")

print(f"Principle (RM): {principle:.2f}")
print(f"Rate (%): {rate:.2f}")
print(f"Time (years): {time}")

matured_value = principle * ((1 + (rate / 100)) ** time)
print(f"Matured value (RM): {matured_value:.2f}")
