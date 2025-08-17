# Lesson 33 - Error Handling in Python

# try, except and finally function
while True:

 try:
    x = int(input("Enter an integer:"))
    y = int(input("Enter another integer:"))
    print(x/y)
    break
 except ZeroDivisionError:
    print("Error: Unable to divide by 0.")
 except ValueError:
    print("Error: Please enter an integer.")
 except(ZeroDivisionError, ValueError):
    print("Error.")
 else:
    print("Other types of error.")
 finally:
    print("This line will run under any circumstances.")
