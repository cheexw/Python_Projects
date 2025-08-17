#Lesson 41 - List Comprehension

#Normal method
def square(x):
    return x ** 2

list = []
for num in range(1,11):
    ans = square(num)
    list.append(ans)

print(list)

#OR
list_2 = []
for x in range(1,11):
    list_2.append(x ** 2)

print(list_2)


#Using list comprehension
list_3 = [x ** 2 for x in range(1,11)]
print(list_3)


#Example 2
grades = [100, 98, 95, 90, 88, 82, 77, 69, 65, 62, 55, 48, 43, 30, 27, 25, 25, 23, 19, 16, 13, 10, 7, 4, 1, 0]
passed_grades = [x for x in grades if x >= 40]
print(passed_grades)

mean = sum(grades)/len(grades)
x_squared = [x ** 2 for x in grades]
print(f"Mean: {mean:.2f} (2 dp)")
print(f"Standard deviation: {((sum(x_squared) / len(grades)) - (mean ** 2)) ** 0.5:.2f} (2 dp)")

