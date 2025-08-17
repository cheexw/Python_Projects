# Lesson 17 - for loop

# for (variable) in (iterable/loopable variable)
for x in range(1,6):
    print(x)

for x in reversed(range(1,6)):
    print(x)
print("Happy new year!")

#continue
mbti = "intj-t"
for x in mbti:
    if x == "j":
        continue
    else:
        print(x)

#break
mbti = "intj-t"
for x in mbti:
    if x == "j":
        break
    else:
        print(x)


# dictionary
# "key": value
my_dict = {"a":1, "b":2, "c":3}

for key, value in my_dict.items():
    print(f"key: {key}")
    print(f"value: {value}")

import math
print(math.factorial(200))
