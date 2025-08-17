#Lesson 38 - Lambda

#Normal function
def double(x):
    return x * 2
print(double(10))

#Lambda function
double_2 = lambda x: x*2
print(double_2(10))

#More than 1 variable
multiply = lambda x,y: x*y
print(multiply(3,5))

#If else in lambda
result = lambda x:f"{x} is an even number" if x % 2 == 0 else f"{x} is an odd number"
print(result(4))
print(result(5))

#Processing string
full_name = lambda first_name, last_name: f"{first_name} {last_name}"
print("Kaedehara", "Kazuha")




