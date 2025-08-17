#Lesson 28 - Default Arguments

def greet_1(name, greeting = "Hello"):
    print(f"{greeting}, {name}.")

#Alternative
def greet_2(name, greeting = "Hello"):
    return greeting + ", " + name + "."


greet_1("Xiao")
greet_1("Xiao", "Hi")

print(greet_2("Xiao"))
print(greet_2("Xiao", "Hi"))


#Default arguments can be only placed at the last variable
'''def greet_1(greeting = "Hello", name):
    print(f"{greeting}, {name}.")'''
#This code is invalid



