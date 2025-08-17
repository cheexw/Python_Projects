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


def create_crossword(order: int, words: list) -> list:

    for a in words:  # To reject values > min(row, column)
        if len(a) > order:
            raise ValueError(f"The word '{a}' is more than {order} characters. Try again.")

    total_word_count = 0
    for a in words:
        total_word_count += len(a)
    if total_word_count > (order ** 2):
        raise ValueError("Total character length exceeded. Try again.")

    result = []
    for i in range(order):
        temp_list = []
        for j in range(order):
            temp_list.append(" ")
        result.append(temp_list)

    words = sorted(words, key=len, reverse=True)  # Process the longer words first
    arrangement = ("horizontal", "vertical", "diagonal")

    count = 0

    while count <= 100:
        count += 1

        for a in words:
            a = a.upper()

            result_before = copy.deepcopy(result)

            possible_comb = []
            for i in range(order - len(a) + 1):
                for j in range(order - len(a) + 1):
                    for k in range(3):
                        temp_list = []
                        temp_list.append(i)
                        temp_list.append(j)
                        temp_list.append(arrangement[k])
                        possible_comb.append(temp_list)

            random.shuffle(possible_comb)

            for i in possible_comb:
                cond = True

                for x in range (len(a)):
                    if cond == False:
                        break
                    if i[2] == "horizontal":
                        to_compare = result[i[0]][i[1] + x]
                        if to_compare != a[x] and to_compare!= " ":
                            cond = False
                    elif i[2] == "vertical":
                        to_compare = result[i[0] + x][i[1]]
                        if to_compare != a[x] and to_compare != " ":
                            cond = False
                    elif i[2] == "diagonal":
                        to_compare = result[i[0] + x][i[1] + x]
                        if to_compare != a[x] and to_compare != " ":
                            cond = False

                if cond == False:
                    continue
                else:
                    for b in a:
                        result[i[0]][i[1]] = b
                        if i[2] == "horizontal":
                            i[1] += 1
                        elif i[2] == "vertical":
                            i[0] += 1
                        elif i[2] == "diagonal":
                            i[0] += 1
                            i[1] += 1
                    break

        if result == result_before:
            result = []
            for i in range(order):
                temp_list = []
                for j in range(order):
                    temp_list.append(" ")
                result.append(temp_list)
            continue
        else:
            break

    return result

def add_random_letters(order, result):
    letter_choices = string.ascii_uppercase
    for i in range(order):
        for j in range(order):
            if result[i][j] == " ":
                result[i][j] = random.choice(letter_choices)

    return result

def create_puzzle_answer(order, result):
    for i in range(order):
        for j in range(order):
            if result[i][j] == " ":
                result[i][j] = "."

    return result


if __name__ == '__main__':
    order_input = input_value("Order", 10, 50)

    words_input = input("Words (Seperated with comma):").strip()
    words = [word.strip() for word in words_input.split(',')]

    puzzle = create_crossword(order_input, words)
    final_puzzle = copy.deepcopy(puzzle)
    puzzle_answer = copy.deepcopy(puzzle)

    final_puzzle = add_random_letters(order_input, final_puzzle)
    puzzle_answer = create_puzzle_answer(order_input, puzzle_answer)

    for row in final_puzzle:
        print(''.join(row))

    for row in puzzle_answer:
        print(''.join(row))