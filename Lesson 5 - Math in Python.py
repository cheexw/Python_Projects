#Lesson 5 - Math in Phyton

#1. Addition, substraction, multiplication, division
balls = 5
balls = balls + 2

print(balls)

balls = balls + 2
print(balls)

#(Simplified version)
balls += 2
print(balls)

balls -= 3
print(balls)

balls *= 5
print(balls)

balls /= 3
print(balls)


#2. Square, Cube
phone = 3

phone **= 2
print(phone)

phone **= 3
print(phone)


#3. Mod (remainder)
# 10 mod 3 = 3(r1)
print(10 % 3)

# 11 mod 3 = 3(r2)
print(11 % 3)

# 12 mod 3 = 4(r0)
print(12 % 3)


#4. Built-in math function
#a. power
print(pow(2,5))
print(pow(7,3))

#b. Max/Min value
x = 1
y = 2
z = 3
print(max(x,y,z))
print(min(x,y,z))

#c. Round off
e = 2.718
print(round(e,2))

#d. Absolute value
a = -5
print(f"Absolute value = {abs(a)}")

#e. Round off (Must round off to the bigger/smaller number)
import math

f = 9.5
print(round(f))
print(math.ceil(f))
print(math.floor(f))

#f. (i) pi
import math

print(math.pi)
print(round(math.pi,2))

# (ii) Calculate the circumference of a circle
radius = float(input("Please enter the radius:"))
c = 2 * math.pi * radius

print(f"The circumference is {round(c,2)}")

#(iii) Calculate the area of a circle
radius = float(input("Please enter the radius:"))
a = math.pi * pow(radius,2)

print(f"The area is {round(a,2)}")