#Lesson 31 - Introduction to Module

#Module use short form
import math as m

print(m.pi)
print(m.e)
print(m.ceil(30.8))


#Import only one function in a module
from math import pi

#No need to use math.pi, just pi
print(pi)


#Create own module
import Lesson_31_module as ma

print(ma.pi)
print(ma.circumference(5))
print(ma.circle_area(5))
print(ma.square_area(5))
print(ma.sphere_volume(5))
print(ma.cube_volume(5))
