# Lesson 34 - File Handling

#34.1 File Detection
import os
str = "C:/Users/User/Downloads/python_workspace/test.txt"

if os.path.exists(str):
    print("Path exists.")
else:
    print("Invalid path.")

if os.path.isfile(str):
    print("The path is a file.")
elif os.path.isdir(str):
    print("The path is a directory.")
else:
    print("Invalid path.")


#34.2 Read File
try:
    with open(str) as file:
        print(file.read())
except FileNotFoundError:
    print("FileNotFoundError")


#34.3 Write File
str_2 = "C:/Users/User/Downloads/python_workspace/test_2.txt"

with open (str_2,"w") as file:
    file.write("Hi!\nWish you good luck!")

with open (str_2,"a") as file:
    file.write("\nHave a good day!")


#34.4 Copy File
import shutil
source = "C:/Users/User/Downloads/python_workspace/test_3a.txt"
destination = "C:/Users/User/Downloads/python_workspace/test_3b.txt"
shutil.copyfile(source, destination)
# shutil.copy()
# shutil.copy2()


#34.5 Delete File
import os
str_4 = "C:/Users/User/Downloads/python_workspace/test_4.txt"

with open (str_4,"w") as file: #Add file
    file.write("...")

os.remove(str_4) #Remove file


folder = r"C:\Users\User\Downloads\python_workspace\empty_folder\test.txt"
#os.rmdir(folder) #This function can only remove empty folder

import shutil
#shutil.rmtree(folder) #This function is VERY DANGEROUS

import send2trash
send2trash.send2trash(folder)





