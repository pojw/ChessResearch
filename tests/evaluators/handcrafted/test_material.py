import chess

from chessresearch.evaluators.handcrafted.material import material_calc

def test_starting_position_is_equal():
    board = chess.Board()

    assert material_calc(board) == 0


def test_black_missing_queen():
    board = chess.Board()
    board.remove_piece_at(chess.D8)

    assert material_calc(board) == 900


def test_white_missing_rook():
    board = chess.Board()
    board.remove_piece_at(chess.A1)

    assert material_calc(board) == -500


def test_both_queens_removed_is_equal():
    board = chess.Board()
    board.remove_piece_at(chess.D1)
    board.remove_piece_at(chess.D8)

    assert material_calc(board) == 0


def test_black_missing_knight():
    board = chess.Board()
    board.remove_piece_at(chess.B8)

    assert material_calc(board) == 320