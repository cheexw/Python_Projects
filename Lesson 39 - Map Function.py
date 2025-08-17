#Lesson 39 - Map Function

store = [
        ("shirt", 100),
        ("jeans", 150),
        ("shoes", 120),
        ("socks", 15)
         ]

to_cny = lambda data: (data[0], data[1] / 1.6)
store_cny = list(map(to_cny, store))
print(store_cny)

to_ntd = lambda data: (data[0], data[1] * 7.1)
store_ntd = list(map(to_ntd, store))
print(store_ntd)

for x in store_ntd:
    print(x)