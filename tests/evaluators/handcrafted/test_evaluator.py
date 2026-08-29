import chess

from chessresearch.evaluators.handcrafted.evaluator import evaluate


def test_evaluator_starting_position():
    board = chess.Board()

    result = evaluate(board)

    assert result.material == 0
    assert result.total == 0


def test_evaluator_black_missing_queen():
    board = chess.Board()
    board.remove_piece_at(chess.D8)

    result = evaluate(board)

    assert result.material == 900
    assert result.total == 900