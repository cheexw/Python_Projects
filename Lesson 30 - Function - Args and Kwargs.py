#Lesson 30 - Args and Kwargs

#Normal function
def add(a,b):
    return a + b

print(add(1,2))

#Args (Denote by *)
#Function of args: to allow users to input multiple variables
#All input variables will be converted into a tuple
def add_args(*args):
    total = 0
    for x in args:
        print(x)
        total += x
    return total

print(add_args(1,2,3))

#Kwargs (Denote by **)
#All input variables will be converted into a dictionary

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

print_info(name = "Benett", age = 18, occupation = "Support")