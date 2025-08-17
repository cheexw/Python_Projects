# Lesson 26 - Dice Roller

import random

dice_art = {
    1: (
        "┌───────┐",
        "│       │",
        "│   ●   │",
        "│       │",
        "└───────┘",
    ),
    2: (
        "┌───────┐",
        "│ ●     │",
        "│       │",
        "│     ● │",
        "└───────┘",
    ),
    3: (
        "┌───────┐",
        "│ ●     │",
        "│   ●   │",
        "│     ● │",
        "└───────┘",
    ),
    4: (
        "┌───────┐",
        "│ ●   ● │",
        "│       │",
        "│ ●   ● │",
        "└───────┘",
    ),
    5: (
        "┌───────┐",
        "│ ●   ● │",
        "│   ●   │",
        "│ ●   ● │",
        "└───────┘",
    ),
    6: (
        "┌───────┐", # 0
        "│ ●   ● │", # 1
        "│ ●   ● │", # 2
        "│ ●   ● │", # 3
        "└───────┘", # 4
    )
}

#To display a value (without spacing)
print(dice_art.get(6))

#To display any one line of the values
print(dice_art.get(6)[0])

#To display the value with line spacing
for i in range (5):
    print(dice_art.get(6)[i])

#Alternative (Same logic)
for i in dice_art.get(6):
    print(i)

#Define a function
def get_dice_number(number):
    for i in range(5):
        print(dice_art.get(number)[i])

#Alternative
def get_dice_number(number):
    for i in dice_art.get(number):
        print(i)

get_dice_number(1)
get_dice_number(3)

num = int(input("Please enter the no. of dices:"))
dice = []

for i in range(num):
    dice_num = random.randint(1,6)
    dice.append(dice_num)

print(dice)

for i in dice:
    get_dice_number(i)

print("Sum:", sum(dice))





