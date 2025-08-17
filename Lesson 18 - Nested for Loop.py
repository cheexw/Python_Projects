#Lesson 18 - Nested for loop

for x in range(1,10):
    print(x, end = " ")

for y in range(5):
    for x in range(1,10):
        print(x, end = " ")
    print()


rows = int(input("Please enter the number of rows:"))
colomns = int(input("Please eter the number of columns:"))
symbol = input("Please enter a symbol:")

for i in range(rows):
    for j in range(colomns):
        print(symbol, end = " ")
    print()