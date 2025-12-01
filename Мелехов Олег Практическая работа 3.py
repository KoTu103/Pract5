import os
import random

# Статистика
STATS_DIR = "stats"
STATS_FILE = os.path.join(STATS_DIR, "game_stats.txt")
os.makedirs(STATS_DIR, exist_ok=True)


def save_stats(result):
    with open(STATS_FILE, "a", encoding="utf-8") as f:
        f.write(result + "\n")


# Поле
def create_board(size):
    return [[" " for _ in range(size)] for _ in range(size)]


def print_board(board):
    size = len(board)
    
    # Печать заголовка столбцов
    print("   ", end="")
    for i in range(size):
        print(f"{i+1:2}", end=" ")
    print()
    
    # Печать разделительной линии
    print("   " + "---" * size)
    
    # Печать строк с данными
    for i, row in enumerate(board):
        print(f"{i+1:2}|", end=" ")
        print(" | ".join(row), "|")
    
    print()


# Проверки
def check_win(board, player):
    size = len(board)
    
    # Проверка строк
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Проверка столбцов
    for col in range(size):
        if all(board[row][col] == player for row in range(size)):
            return True
    
    # Проверка главной диагонали
    if all(board[i][i] == player for i in range(size)):
        return True
    
    # Проверка побочной диагонали
    if all(board[i][size - 1 - i] == player for i in range(size)):
        return True
    
    return False


def check_draw(board):
    return all(cell != " " for row in board for cell in row)


# Ходы
def get_move(board):
    size = len(board)
    
    while True:
        try:
            row = int(input("Строка: ")) - 1
            col = int(input("Столбец: ")) - 1
            
            if row not in range(size) or col not in range(size):
                print(f"Введите числа от 1 до {size}")
                continue
                
            if board[row][col] != " ":
                print("Клетка занята")
                continue
                
            return row, col
            
        except ValueError:
            print("Ошибка ввода. Введите числа.")


def bot_move(board):
    size = len(board)
    free_cells = []
    
    for i in range(size):
        for j in range(size):
            if board[i][j] == " ":
                free_cells.append((i, j))
    
    return random.choice(free_cells) if free_cells else (0, 0)


# Игра
def play_game():
    print("\n" + "="*40)
    print("      ИГРА В КРЕСТИКИ-НОЛИКИ")
    print("="*40)
    
    # Размер поля
    while True:
        try:
            size = int(input("\nРазмер поля (>=3): "))
            if size < 3:
                print("Минимальный размер поля - 3")
                continue
            break
        except ValueError:
            print("Введите целое число")
    
    board = create_board(size)
    
    # Режим игры
    print("\nВыберите режим игры:")
    print("1 - Игрок против игрока")
    print("2 - Игрок против бота")
    
    while True:
        mode = input("Ваш выбор (1 или 2): ")
        if mode in ("1", "2"):
            break
        print("Введите 1 или 2")
    
    # Первый ход
    current_player = random.choice(["X", "O"])
    print(f"\nПервым ходит: {current_player}")
    
    moves_count = 0
    
    while True:
        print(f"\nХод №{moves_count + 1}")
        print_board(board)
        print(f"Ходит игрок: {current_player}")
        
        if mode == "2" and current_player == "O":
            row, col = bot_move(board)
            print(f"Бот выбрал: строка {row + 1}, столбец {col + 1}")
        else:
            row, col = get_move(board)
        
        board[row][col] = current_player
        moves_count += 1
        
        if check_win(board, current_player):
            print_board(board)
            print(f"\n{'═'*40}")
            print(f"   ПОБЕДИЛ ИГРОК {current_player}!")
            print(f"{'═'*40}")
            save_stats(f"Победил {current_player} на поле {size}x{size}")
            break
        
        if check_draw(board):
            print_board(board)
            print(f"\n{'═'*40}")
            print("        НИЧЬЯ!")
            print(f"{'═'*40}")
            save_stats(f"Ничья на поле {size}x{size}")
            break
        
        current_player = "O" if current_player == "X" else "X"


# Статистика игр
def show_stats():
    if not os.path.exists(STATS_FILE):
        print("Статистика пока пуста")
        return
    
    print("\n" + "═"*40)
    print("        СТАТИСТИКА ИГР")
    print("═"*40)
    
    with open(STATS_FILE, "r", encoding="utf-8") as f:
        games = f.readlines()
    
    if not games:
        print("Статистика пока пуста")
        return
    
    total_games = len(games)
    wins_x = sum(1 for game in games if "Победил X" in game)
    wins_o = sum(1 for game in games if "Победил O" in game)
    draws = sum(1 for game in games if "Ничья" in game)
    
    print(f"Всего игр: {total_games}")
    print(f"Побед X: {wins_x}")
    print(f"Побед O: {wins_o}")
    print(f"Ничьих: {draws}")
    print("\nПоследние 5 игр:")
    
    for i, game in enumerate(games[-5:][::-1], 1):
        print(f"{i}. {game.strip()}")


# Главное меню
def main():
    while True:
        print("\n" + "═"*40)
        print("        ГЛАВНОЕ МЕНЮ")
        print("═"*40)
        print("1 - Новая игра")
        print("2 - Посмотреть статистику")
        print("3 - Выйти")
        
        choice = input("\nВаш выбор (1-3): ")
        
        if choice == "1":
            play_game()
        elif choice == "2":
            show_stats()
        elif choice == "3":
            print("\nСпасибо за игру!")
            break
        else:
            print("Пожалуйста, выберите 1, 2 или 3")


if __name__ == "__main__":
    main()