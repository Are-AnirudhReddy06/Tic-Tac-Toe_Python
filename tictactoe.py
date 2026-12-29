# tic tac toe game with AI

import random

blank = ' '

def show_board(board):
    print("")
    print("", board[0], "|", board[1], "|", board[2])
    print(" --|---|--")
    print("", board[3], "|", board[4], "|", board[5])
    print(" --|---|--")
    print("", board[6], "|", board[7], "|", board[8])
    print("")

def check_winner(board, who):
    # check all the rows first
    if board[0] == who and board[1] == who and board[2] == who:
        return True
    if board[3] == who and board[4] == who and board[5] == who:
        return True
    if board[6] == who and board[7] == who and board[8] == who:
        return True

    # now columns
    if board[0] == who and board[3] == who and board[6] == who:
        return True
    if board[1] == who and board[4] == who and board[7] == who:
        return True
    if board[2] == who and board[5] == who and board[8] == who:
        return True

    # diagonals (the ones going corner to corner)
    if board[0] == who and board[4] == who and board[8] == who:
        return True
    if board[2] == who and board[4] == who and board[6] == who:
        return True

    return False

def board_is_full(board):
    return all(spot != blank for spot in board)

def get_empty_spots(board):
    return [i for i, spot in enumerate(board) if spot == blank]

def minimax(board, depth, alpha, beta, my_turn, computer, player):
    if check_winner(board, computer):
        return 10 - depth
    if check_winner(board, player):
        return depth - 10
    if board_is_full(board):
        return 0

    if my_turn:
        best = -1000
        for i in get_empty_spots(board):
            board[i] = computer
            score = minimax(board, depth + 1, alpha, beta, False, computer, player)
            board[i] = blank
            if score > best:
                best = score
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = 1000
        for i in get_empty_spots(board):
            board[i] = player
            score = minimax(board, depth + 1, alpha, beta, True, computer, player)
            board[i] = blank
            if score < best:
                best = score
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best

def get_computer_move(board, difficulty, computer, player):
    empty_spots = get_empty_spots(board)
    if not empty_spots:
        return -1

    # Easy: 50% random move if available
    if difficulty == 'easy':
        if random.random() < 0.6:
            return random.choice(empty_spots)
        # otherwise fall through to minimax

    # Medium: 30% random move, else best move
    if difficulty == 'medium':
        if random.random() < 0.3:
            return random.choice(empty_spots)

    # Unbeatable / fallback for medium/easy
    best_score = -1000
    best_spot = empty_spots[0]

    for i in empty_spots:
        board[i] = computer
        this_score = minimax(board, 0, -1000, 1000, False, computer, player)
        board[i] = blank

        if this_score > best_score:
            best_score = this_score
            best_spot = i

    return best_spot

def get_player_symbol():
    while True:
        choice = input("Do you want to play as X or O? (X goes first): ").strip().upper()
        if choice in ['X', 'O']:
            return choice
        print("Invalid choice. Please type 'X' or 'O'.")

def get_difficulty():
    print("\nSelect Difficulty:")
    print(" 1. Easy")
    print(" 2. Medium")
    print(" 3. Unbeatable")
    while True:
        choice = input("Choose difficulty (1-3): ").strip()
        if choice == '1':
            return 'easy'
        elif choice == '2':
            return 'medium'
        elif choice == '3' or choice == '':
            return 'unbeatable'
        print("Invalid option. Please choose 1, 2, or 3.")

def main():
    print("============================")
    print("   TIC TAC TOE vs AI")
    print("============================")

    stats = {'wins': 0, 'losses': 0, 'draws': 0}

    playing = True
    while playing:
        player = get_player_symbol()
        computer = 'O' if player == 'X' else 'X'
        difficulty = get_difficulty()

        board = [blank] * 9
        current_turn = 'X' # X always goes first in Tic Tac Toe

        print(f"\nYou are {player}, Computer is {computer}. Difficulty: {difficulty.capitalize()}")
        print("Pick a number 1-9 to play")
        show_board(['1', '2', '3', '4', '5', '6', '7', '8', '9'])

        game_over = False

        while not game_over:
            if current_turn == player:
                # Player turn
                got_valid_move = False
                while not got_valid_move:
                    try:
                        user_input = input(f"Your move as {player} (1-9): ")
                        move = int(user_input) - 1

                        if 0 <= move <= 8:
                            if board[move] == blank:
                                board[move] = player
                                got_valid_move = True
                            else:
                                print("That spot is taken! Try another.")
                        else:
                            print("Number must be between 1 and 9.")
                    except ValueError:
                        print("That's not a number, please type a number.")
                    except (KeyboardInterrupt, EOFError):
                        print("\nExiting game. Goodbye!")
                        return

                show_board(board)

                if check_winner(board, player):
                    print("🎉 Incredible! You won!")
                    stats['wins'] += 1
                    game_over = True
                    break

                if board_is_full(board):
                    print("It's a draw!")
                    stats['draws'] += 1
                    game_over = True
                    break

                current_turn = computer
            else:
                # Computer turn
                print("Computer is thinking...")
                ai_spot = get_computer_move(board, difficulty, computer, player)
                if ai_spot != -1:
                    board[ai_spot] = computer
                    print(f"Computer played spot {ai_spot + 1}")

                show_board(board)

                if check_winner(board, computer):
                    print("🤖 Computer wins! Better luck next time.")
                    stats['losses'] += 1
                    game_over = True
                    break

                if board_is_full(board):
                    print("It's a draw!")
                    stats['draws'] += 1
                    game_over = True
                    break

                current_turn = player

        print(f"\nScoreboard -> Wins: {stats['wins']} | Losses: {stats['losses']} | Draws: {stats['draws']}")
        
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != 'y' and again != 'yes':
            print("Thanks for playing! Goodbye.")
            playing = False

if __name__ == '__main__':
    main()
