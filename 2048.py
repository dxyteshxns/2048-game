import random


def game_deck():
    deck = [[0] * 4 for _ in range(4)]
    add_tile(deck)
    add_tile(deck)
    return deck


def generate_random():
    return random.choices([2, 4], weights=[0.9, 0.1])[0]


def add_tile(deck):
    empty_tile = [(i, j) for i in range(4) for j in range(4) if deck[i][j] == 0]
    if empty_tile:
        i, j = random.choice(empty_tile)
        deck[i][j] = generate_random()


def print_deck(deck):
    size = len(deck)
    print("+" + "----+" * size)

    for row in deck:
        print("|", end="")
        for cell in row:
            if cell == 0:
                print("    |", end="")
            else:
                print(f"{cell:4}|", end="")
        print()
        print("+" + "----+" * size)


def game_over(deck):
    if any(0 in row for row in deck):
        return False
    for i in range(4):
        for j in range(4):
            if i < 3 and deck[i][j] == deck[i + 1][j]:
                return False
            if j < 3 and deck[i][j] == deck[i][j + 1]:
                return False
    return True


def slide_and_merge(row):
    new_row = [tile for tile in row if tile != 0]
    new_row_merged = []
    skip = False
    for i in range(len(new_row)):
        if skip:
            skip = False
            continue
        if i + 1 < len(new_row) and new_row[i] == new_row[i + 1]:
            new_row_merged.append(new_row[i] * 2)
            skip = True
        else:
            new_row_merged.append(new_row[i])
    new_row_merged += [0] * (4 - len(new_row_merged))
    return new_row_merged


def move(deck, direction):
    if direction == 'w':
        columns = []
        for col in range(4):
            column = [deck[row][col] for row in range(4)]
            merged_column = slide_and_merge(column)
            columns.append(merged_column)

        for row in range(4):
            for col in range(4):
                deck[row][col] = columns[col][row]

    elif direction == 's':
        columns = []
        for col in range(4):
            column = [deck[row][col] for row in range(3, -1, -1)]
            merged_column = slide_and_merge(column)
            columns.append(merged_column)

        for row in range(4):
            for col in range(4):
                deck[3 - row][col] = columns[col][row]

    elif direction == 'a':
        for i in range(4):
            deck[i] = slide_and_merge(deck[i])

    elif direction == 'd':
        for i in range(4):
            deck[i] = slide_and_merge(deck[i][::-1])[::-1]
    elif direction != "w" or direction != "s" or direction != "a" or direction != "d":
        print("Invalid direction")


def play_game():
    deck = game_deck()
    while True:
        print_deck(deck)
        if game_over(deck):
            print("Конец игры все поля заполнены!")
            break
        move_input = input(
            "Для перемещения строк вверх нажмите 'w',\nВлево нажмите 'a',\nВниз нажмите 's',\nВправо нажмите 'd',\nДля выхода из игры нажмите 'q'. \nВаш ход: ").strip().lower()
        if move_input in ('w', 'a', 's', 'd'):
            prev_deck = [row[:] for row in deck]
            move(deck, move_input)
            if deck != prev_deck:
                add_tile(deck)
        if move_input == 'q':
            print('Спасибо за игру')
            break
        if move_input not in ("w", "s", "d", "a", "q"):
            print("\nТакого хода нет. Выберите ход из списка")


if __name__ == "__main__":
    print("Игра 2048")
    play_game()
