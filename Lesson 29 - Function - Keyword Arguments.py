#Lesson 29 - Keyword Arguments

def hello(greeting, title, first_name, last_name):
    print(f"{greeting}, {title} {first_name} {last_name}")

hello("Hello", "Mr.", "Kaedehara", "Kazuha")
hello(greeting="Hello", title="Mr.", last_name="Kazuha", first_name="Kaedehara")



