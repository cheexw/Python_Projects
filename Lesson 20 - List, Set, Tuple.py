#Lesson 20 - List, Set, Tuple

#20.1 List
#20.1.1 Represent it
fruits = ["apple", "orange", "banana", "coconut"]

#20.1.2 Find words in the list
print(fruits[0])

for x in fruits:
    print (x)

#20.1.3 Adding a new word
fruits.append("guava")
print(fruits)

#20.1.4 Remove a word
fruits.remove("coconut")
print(fruits)

#20.1.5 Find the position of a word (Refer lesson 13)
print(fruits.index("banana"))

#20.1.6 Adding the same word
fruits.append("apple")
fruits.append("apple")
print(fruits)

#20.1.7 Find the total number of a word in a list (Refer lesson 11)
count = fruits.count("apple")
print(count)

#20.1.8 Reverse the list
print(fruits)
fruits.reverse()
print(fruits)


#20.2 Set
#20.2.1 Represent sets
fruits_set = {"apple", "orange", "banana"}

#20.2.2 Find words in a set
for y in fruits_set:
    print (y, end = " ")
print (" ")

#20.2.3 Elements in a set cannot be repeated
#20.2.4 Sequence in a set is not important
fruits_set.add("apple")
for y in fruits_set:
    print(y, end = " ")
print(" ")

fruits_set.add("watermelon")
for y in fruits_set:
    print(y, end = " ")
print(" ")

#20.2.5 Determine whether an element is in the set (Refer lesson 6)
if "apple" in fruits_set:
    print("There's an apple.")

if "guava" in fruits_set:
    print("There's a guava.")
else:
    print("No guava.")


#20.3 Tuple
#20.3.1 Represent tuple
fruits_tuple = ("apple", "orange", "banana", "apple")

#20.3.2 Find the total number of elements in a tuple
apple_count = fruits_tuple.count("apple")
print(apple_count)

#20.3.3 Find the position of an element in a tuple
orange_index = fruits_tuple.index("orange")
print(orange_index)

#20.3.4 Elements cannot be added nor removed in a tuple
# Therefore, fruits_tuple.add is invalid
