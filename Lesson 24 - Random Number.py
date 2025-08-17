import random

help(random)

# 24.1 To generate a random integer within a range
print(random.randint(1,10))

# 24.2 To generate a random float between 0 to 1
print(random.random())

# 24.3 To choose within a given options
options = ("Rock", "Paper", "Scissor")
print(random.choice(options))

# 24.4 To shuffle a list
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "A", "J", "Q", "K"]
random.shuffle(cards)
print(cards)


# 24.5 Number guessing game
number = random.randint(1,100)
guesses = 0

while True:
    guesses += 1
    print(f"Guess count: {guesses}")
    guess = int(input("Please input an integer between 1 and 100:"))
    if guess < number:
        print("The number is too small.")
    elif guess > number:
        print("The number is too large.")
    else:
        print(f"Congratulations! The number is {number}.")
        print(f"You used {guesses} guess(es).")
        break

