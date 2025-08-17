# Leson 32 - Scope

'''
4 terms:
Local
Enclosed
Global
Built-in
'''

#Example (involving variables):
a = 1
b = 5
print("a:", a)
print("b:", b)

def func_1():
    b = 2
    print("a:", a)
    print("b:", b)
    def func_2():
        c = 3
        print("a:", a)
        print("b:", b)
        print("c:", c)
    func_2()

func_1()

'''
Explanation:
Local: func_1 has a local variable of b = 2, and func_2 has a local variable of c = 3
Enclosed: b = 2 is an enclosed variable to func_2, bacause it belongs to func_1. 
func_2 uses the value in func_1 to run the print() function
Global: a = 1 and b = 5 is global. 
Although b = 5 has been declared, b = 2 in func_1 has higher priority
'''

from math import e

def func_3():
    print(round(e))

func_3()

'''Built-in: Built-in variables in python'''