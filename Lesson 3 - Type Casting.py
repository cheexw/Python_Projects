# Lesson 3 - Type Casting

age = 18
gpa = 3.75
name = "Bryan"
add_math = True

#change integer to float
age = float(age)
print(age)
print(type(age))

#change float to integer
gpa = int(gpa)
print(gpa)
print(type(gpa))

#change string to boolean (default True)
name = bool(name)
print(name)
print(type(name))

#change boolean to string
add_math = str(add_math)
print(add_math)
print(type(add_math))

#Change string to float (default 1.0)
name = float(name)
print(name)
print(type(name))


#Hidden type casting
x = 50
y = 5.0

answer = x/y
print(answer)
print(type(answer))

x = 2*x/y
print(x)
print(type(x))

