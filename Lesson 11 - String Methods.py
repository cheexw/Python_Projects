#Lesson 11 - String Methods

#1. To check how to use strings
help(str)

name = "bryan ali ahmad"

#2. To show the total number of characters in a word/sentence
length = len(name)
print(f"Your name has a total of {length} characters.")

#3. To find the location of the first space/any letters in a word/sentence
#take note that the letters are counted from 0,1,2,3,...
space_pos = name.find(" ")
print("The first space appears at the", space_pos, "th letters")

#4.To capitalize the first letter of a word
name_capitalized = name.capitalize()
print("Your name (with the first letter capitalized) is", name_capitalized)

#5. To capitalize every letters
name_upper = name.upper()
print("Your name (with every word capitalized) is", name_upper)

#6. To lower case every letters
name_lower = name.lower()
print("Your name (with every word lower cased) is", name_lower)

#7. To count the total number of symbols/letters in a word/sentence
phone_number = "012-3456-7890"

dash_count = phone_number.count("-")
print("Your phone number has a total of", dash_count, "dashes.")

#8. To replace a symbol/word with another one
phone_number = phone_number.replace("-", " ")
print("Your phone number (with all dashes replaced by spaces) is", phone_number)


# Practice: To verify the username

username = input("Please enter your username:")

if len(username) > 12:
    print("Your username cannot be longer than 12 letters.")
elif " " in username:
    print("Your username cannot consists of blank spaces.")
elif not username.isalpha():
    print("Your username cannot consists of numbers.")
else:
    print("Welcome ",username)

#Practice: To count the number of words

whetting_your_appetite = "Python is an easy to learn, powerful programming language. It has efficient high level data structures and a simple but effective approach to object oriented programming. This tutorial introduces the reader informally to the basic concepts and features of the Python language and system. For a description of standard objects and modules..."

ans = whetting_your_appetite.split(" ")

print(ans)

length = len(ans)
print(length)

text = "genshin"

print(text)
print(len(text))

text_2 = ["honkai", "star", "rail"]

print(text_2)
print(len(text_2))