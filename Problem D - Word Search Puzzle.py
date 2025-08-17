import random
import string
import copy

def input_value(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(f"{prompt} (must between {min_value} and {max_value} inclusive):"))
            if value < min_value:
                print(f"Must be an integer greater than or equal to {min_value}. Try again.")
            elif value > max_value:
                print(f"Must be an integer greater than or equal to {max_value}. Try again.")
            else:
                break
        except ValueError:
            print("Must be an integer. Try again.")

    return value


def create_crossword(row: int, column: int, words: list) -> list:

    max_length = min(row, column)
    for a in words:  # To reject values > min(row, column)
        if len(a) > max_length:
            raise ValueError(f"The word '{a}' is more than {max_length} characters. Try again.")

    result = []
    for i in range(1, row + 1):
        temp_list = []
        for j in range(1, column + 1):
            temp_list.append(" ")
        result.append(temp_list)

    words = sorted(words, key=len, reverse=True)  # Process the longer words first
    arrangement = ("horizontal", "vertical", "diagonal")

    for a in words:
        a = a.upper()
        count = 0

        while count <= 50:  # Consider the duplicate cases. Give max 50 trials to each word.
            if count == 50:
                raise ValueError("Unable to create the puzzle. Try again with other words.")
            count += 1

            arrange_choice = random.choice(arrangement)
            if arrange_choice == "horizontal":
                row_choice = random.randint(1, row)
                column_choice = random.randint(1, column - len(a) + 1)
            elif arrange_choice == "vertical":
                row_choice = random.randint(1, row - len(a) + 1)
                column_choice = random.randint(1, column)
            elif arrange_choice == "diagonal":
                row_choice = random.randint(1, row - len(a) + 1)
                column_choice = random.randint(1, column - len(a) + 1)

            cond = True
            for i in range(1, len(a) + 1):  # Compare each character from the word with the puzzle.
                if cond == False:
                    break

                if arrange_choice == "horizontal":
                    to_compare = result[row_choice - 1][column_choice + i - 2]
                    if to_compare != a[i - 1] and to_compare != " ":
                        cond = False
                elif arrange_choice == "vertical":
                    to_compare = result[row_choice + i - 2][column_choice - 1]
                    if to_compare != a[i - 1] and to_compare != " ":
                        cond = False
                elif arrange_choice == "diagonal":
                    to_compare = result[row_choice + i - 2][column_choice + i - 2]
                    if to_compare != a[i - 1] and to_compare != " ":
                        cond = False

            if cond == False:
                continue
            else:
                for b in a:
                    result[row_choice - 1][column_choice - 1] = b
                    if arrange_choice == "horizontal":
                        column_choice += 1
                    elif arrange_choice == "vertical":
                        row_choice += 1
                    elif arrange_choice == "diagonal":
                        row_choice += 1
                        column_choice += 1
                break

    return result

def add_random_letters(row, column, result):
    letter_choices = string.ascii_uppercase
    for i in range(1, row + 1):
        for j in range(1, column + 1):
            if result[i - 1][j - 1] == " ":
                result[i - 1][j - 1] = random.choice(letter_choices)

    return result

def create_puzzle_answer(row, column, result):
    for i in range(1, row + 1):
        for j in range(1, column + 1):
            if result[i - 1][j - 1] == " ":
                result[i - 1][j - 1] = "."

    return result


if __name__ == '__main__':
    row_input = input_value("Row", 10, 50)
    column_input = input_value("Column", 10, 50)

    words_input = input("Words (Seperate with comma):").strip()
    words = [word.strip() for word in words_input.split(',')]

    puzzle = create_crossword(row_input, column_input, words)
    final_puzzle = copy.deepcopy(puzzle)
    puzzle_answer = copy.deepcopy(puzzle)

    final_puzzle = add_random_letters(row_input, column_input, final_puzzle)
    puzzle_answer = create_puzzle_answer(row_input, column_input, puzzle_answer)

    for row in final_puzzle:
        print(''.join(row))

    for row in puzzle_answer:
        print(''.join(row))