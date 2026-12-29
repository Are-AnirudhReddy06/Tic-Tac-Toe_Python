import unittest
from tictactoe import check_winner, board_is_full, get_empty_spots, minimax, get_computer_move

class TestTicTacToe(unittest.TestCase):

    def test_check_winner_rows(self):
        board1 = ['X', 'X', 'X', ' ', ' ', ' ', ' ', ' ', ' ']
        self.assertTrue(check_winner(board1, 'X'))
        self.assertFalse(check_winner(board1, 'O'))

        board2 = [' ', ' ', ' ', 'O', 'O', 'O', ' ', ' ', ' ']
        self.assertTrue(check_winner(board2, 'O'))

    def test_check_winner_cols(self):
        board = ['X', ' ', ' ', 'X', ' ', ' ', 'X', ' ', ' ']
        self.assertTrue(check_winner(board, 'X'))

    def test_check_winner_diagonals(self):
        board = ['O', ' ', ' ', ' ', 'O', ' ', ' ', ' ', 'O']
        self.assertTrue(check_winner(board, 'O'))

    def test_board_is_full(self):
        empty_board = [' '] * 9
        self.assertFalse(board_is_full(empty_board))

        full_board = ['X', 'O', 'X', 'X', 'O', 'O', 'O', 'X', 'X']
        self.assertTrue(board_is_full(full_board))

    def test_get_empty_spots(self):
        board = ['X', 'O', ' ', ' ', 'X', ' ', 'O', ' ', ' ']
        empty = get_empty_spots(board)
        self.assertEqual(empty, [2, 3, 5, 7, 8])

    def test_minimax_winning_move(self):
        # O can win immediately at spot 2 (index 2)
        board = ['O', 'O', ' ', 'X', 'X', ' ', ' ', ' ', ' ']
        score = minimax(board, 0, -1000, 1000, True, 'O', 'X')
        self.assertGreater(score, 0)

    def test_computer_blocks_or_wins(self):
        # O should pick winning spot index 2
        board = ['O', 'O', ' ', 'X', 'X', ' ', ' ', ' ', ' ']
        move = get_computer_move(board, 'unbeatable', 'O', 'X')
        self.assertEqual(move, 2)

if __name__ == '__main__':
    unittest.main()
