#Lesson 35 - Object-Oriented Programming (OOP)

#35.1 Introduction to OOP
#An *object* is a the *instance* of a *class*
#物件 (object) 是类别 (class) 的实例 (instance)

class vehicle:
    wheels = 4 #35.2 Declare class variable here
    def __init__(self, brand, model, year, colour): #To initialize a function
        self.brand = brand
        self.model = model
        self.year = year
        self.colour = colour

    def drive(self):
        return self.model + " is driving"

    def stop(self):
        return self.model + " had stopped"

car_1 = vehicle("Toyota", "Camry", 2020, "black")
car_2 = vehicle("Ford", "Mustang", 2023, "yellow")

print(car_1.brand, car_1.model, car_1.year, car_1.colour)
print(car_2.brand, car_2.model, car_2.year, car_2.colour)

print(car_1.drive())
print(car_2.drive())
print(car_1.stop())
print(car_2.stop())


#35.2 Class Variables
#In 35.1, all the variables are given to the *objects*
#Variables can be also given to a class
#All objects under the class will acquire the same variables (default), unless specified
motor_1 = vehicle("Honda", "Vario", 2019, "red")
print(car_1.wheels)
print(car_2.wheels)

motor_1.wheels = 2
print(motor_1.wheels)


#35.3 Inheritance in OOP
class animal:
    alive = True

    def __init__(self, species):
        self.species = species

    def eat(self):
        return f"{self.species} is currently eating.".capitalize()

    def sleep(self):
        return f"{self.species} is currently sleeping.".capitalize()

class rabbit(animal): #Inheritance
    def jump(self):
        return f"{self.species} is jumping.".capitalize()

dog = animal("dog")
print(dog.eat())
print(dog.sleep())
#dog.jump() is invalid

rabbit = rabbit("rabbit")
print(rabbit.eat())
print(rabbit.sleep())
print(rabbit.jump())

class fish(animal):
    def swim(self):
        return f"{self.species} is currently swimming.".capitalize()

fish = fish("fish")
print(fish.swim())

class eagle(animal):
    def fly(self):
        return f"{self.species} is currently flying.".capitalize()

eagle = eagle("eagle")
print(eagle.fly())


#35.4 Overriding in OOP
#Refer back the main class in 35.3
class rabbit(animal): #Overriding happens here (Overwriting the main class function)
    def eat(self):
        return f"{self.species} is eating a carrot.".capitalize()

rabbit = rabbit("rabbit")
print(rabbit.eat())

#Divide the class into further small groups (Inheritance)
class mammal(animal):
    def hi(self):
        return f"I am a mammal."

class dog(mammal):
    def eat(self):
        return f"{self.species} is eating a bone.".capitalize()
dog = dog("dog")
print(dog.eat())

class cat(mammal):
    def eat(self):
        return f"{self.species} is eating a fish.".capitalize()
cat = cat("cat")
print(cat.eat())


#35.5 Chaining Functions in OOP
class car:
    def start_eng(self):
        print("You have started the engine.")
        return self

    def drive(self):
        print("You are driving the car.")
        return self

    def brake(self):
        print("You have stepped the brake.")
        return self

    def turn_off(self):
        print("You have turned off the engine.")
        return self

proton = car()
proton.start_eng().drive().brake().turn_off()
#After executing each function, it returns the self value,
#therefore the self value can be used to execure another functions on the same line


#35.6 Super function in OOP
class shape:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        print("Variables of the shape are successfully initialised")

class square(shape):
    def __init__(self, length, width):
        super().__init__(length, width) #Saving space, no need to write self.length...
        print("Variables of the square are successfully initialised.")
square = square(8964, 8964)

class cube(shape):
    def __init__(self, length, width, height):
        super().__init__(length, width)
        self.height = height
        print("Variables of the cube are sucessfully initialised.")
cube = cube(502, 502, 502)


#35.7 Object as Argument
class car:
    colour = None

def colour_change(car, colour):
    car.colour = colour

car_1 = car()
car_2 = car()
car_3 = car()

print(car_1.colour)
print(car_2.colour)
print(car_3.colour)

colour_change(car_1, "red")
colour_change(car_2, "blue")
colour_change(car_3, "black")

print(car_1.colour)
print(car_2.colour)
print(car_3.colour)


#35.8 Duck Typing in OOP
class duck:
    def walk(self):
        print("The duck is walking.")
    def talk(self):
        print("Quack!")

class chicken:
    def walk(self):
        print("The chicken is walking.")
    def talk(self):
        print("基!")

class person:
    def catch(self, duck):
        duck.walk()
        duck.talk()

duck = duck()
chicken = chicken()
person = person()

person.catch(duck)
person.catch(chicken)
#Although the function declared is referring to duck,
#however if the functions inside both classes are the same, chicken is still accepted

#This is the end of OOP!