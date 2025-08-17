#Lesson 22 - Dictionary

# 22.1 Representing dictionaries
# Key: Value
capital = {
    "United States": "Washington DC",
    "Japan": "Tokyo",
    "Malaysia": "Kuala Lumpur",
    "Indonesia": "Jakarta"}

# 22.2 Check the respective value of a key
print(capital.get("Japan"))
print(capital.get("Malaysia"))
print(capital.get("France"))

# 22.3 Update/Add new keys/values
capital.update({"Philipines": "Manila"})
print(capital)

# 22.4 Remove a key/value
capital.pop("United States")
print(capital)

# 22.5 To display values only
print(capital.values())

# 22.6 To display everything
print(capital.items())

