#Lesson 13 - Email Slicer

email = "ilovepython@gmail.com"

# email.index is the same as email.find; their function is to find the location of the first specified characters
index = email.index("@")
index = email.find("@")
print(index)
print(email[:index])
print((email[index:]))

# Add +1 to remove the character after slicing
print(email[index + 1:])
