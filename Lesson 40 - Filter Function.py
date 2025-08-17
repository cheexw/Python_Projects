#Lesson 40 - Filter Function

friends = [
        ("Venti", 18),
        ("Zhongli", 6000),
        ("Barbara", 16),
        ("Keqing", 20),
        ("Thoma", 25),
        ("Kazuha", 16)
        ]

age_filter = lambda data: data[1] >= 18

can_drink = list(filter(age_filter, friends))

for friend in can_drink:
    print(friend[0])
    print(friend)

