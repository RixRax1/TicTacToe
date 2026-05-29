WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

PLAYERS = ("X", "O")


def print_title():
    print()
    print("=" * 35)
    print("          TIC TAC TOE")
    print("=" * 35)
    print("X goes first. Choose a square from 1 to 9.")
    print()


def format_square(square):
    if square == "X":
        return "[X]"
    if square == "O":
        return "[O]"
    return f" {square} "


def display_board(board):
    rows = [
        board[0:3],
        board[3:6],
        board[6:9],
    ]

    print()
    print("  +-----+-----+-----+")
    for row in rows:
        print(
            f"  | {format_square(row[0])} "
            f"| {format_square(row[1])} "
            f"| {format_square(row[2])} |"
        )
        print("  +-----+-----+-----+")
    print()


def get_game_mode():
    while True:
        print("Game mode")
        print("  1. Two players")
        print("  2. Play against the computer")
        mode = input("Choose 1 or 2: ").strip()

        if mode in ("1", "2"):
            return mode

        print("Invalid choice. Please choose 1 or 2.\n")


def get_player_move(board, player):
    while True:
        move = input(f"Player {player}, choose an open square: ").strip()

        if not move.isdigit():
            print("Please enter a number from 1 to 9.\n")
            continue

        square = int(move)
        if square < 1 or square > 9:
            print("That square does not exist. Choose 1 to 9.\n")
            continue

        index = square - 1
        if board[index] in PLAYERS:
            print("That square is already taken. Try another one.\n")
            continue

        return index


def get_available_moves(board):
    return [index for index, square in enumerate(board) if square not in PLAYERS]


def find_winning_move(board, player):
    for move in get_available_moves(board):
        board_copy = board.copy()
        board_copy[move] = player
        if get_winner(board_copy) == player:
            return move
    return None


def get_computer_move(board):
    winning_move = find_winning_move(board, "O")
    if winning_move is not None:
        return winning_move

    blocking_move = find_winning_move(board, "X")
    if blocking_move is not None:
        return blocking_move

    preferred_moves = (4, 0, 2, 6, 8, 1, 3, 5, 7)
    for move in preferred_moves:
        if move in get_available_moves(board):
            return move

    return None


def get_winner(board):
    for line in WINNING_LINES:
        first, second, third = line
        if board[first] == board[second] == board[third]:
            return board[first]
    return None


def is_draw(board):
    return all(square in PLAYERS for square in board)


def switch_player(player):
    if player == "X":
        return "O"
    return "X"


def print_round_header(game_mode, current_player):
    if game_mode == "2" and current_player == "O":
        print("Computer's turn")
    else:
        print(f"Player {current_player}'s turn")


def print_result(message):
    print("=" * 35)
    print(message)
    print("=" * 35)
    print()


def play_game(game_mode):
    board = [str(number) for number in range(1, 10)]
    current_player = "X"

    print("Board guide: open squares show their number.")

    while True:
        print_round_header(game_mode, current_player)
        display_board(board)

        if game_mode == "2" and current_player == "O":
            move = get_computer_move(board)
            print(f"Computer chooses square {move + 1}.\n")
        else:
            move = get_player_move(board, current_player)

        board[move] = current_player

        winner = get_winner(board)
        if winner:
            display_board(board)
            if game_mode == "2" and winner == "O":
                print_result("Computer wins!")
            else:
                print_result(f"Player {winner} wins!")
            return

        if is_draw(board):
            display_board(board)
            print_result("It is a draw!")
            return

        current_player = switch_player(current_player)


def main():
    print_title()

    while True:
        game_mode = get_game_mode()
        print()
        play_game(game_mode)
        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("\nThanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
