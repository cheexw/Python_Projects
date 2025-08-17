#Lesson 27 - Function

#Define a function
def say_hello():
    print("Hello~")

say_hello()
say_hello()
say_hello()

#Insert variables
def greeting(name):
    print("Hello", name)

greeting("Kazuha")
greeting("Kinich")

#Return
def add(x, y):
    return x + y
print(add(3, 5))
print(add(7, 9))

def subt(x, y):
    return x - y
print(subt(4, 7))
print(subt(8, 16))


def name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

print(name("kaedehara", "kazuha"))
