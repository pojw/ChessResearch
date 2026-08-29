import chess

from chessresearch.evaluators.handcrafted.piece_square import piece_square_calc


def test_starting_position_is_balanced():
    board = chess.Board()

    assert piece_square_calc(board) == 0


def test_center_knight_better_than_corner_knight():
    corner = chess.Board(None)
    corner.set_piece_at(chess.A1, chess.Piece(chess.KNIGHT, chess.WHITE))

    center = chess.Board(None)
    center.set_piece_at(chess.D4, chess.Piece(chess.KNIGHT, chess.WHITE))

    assert piece_square_calc(center) > piece_square_calc(corner)


def test_black_center_knight_is_negative_for_white():
    board = chess.Board(None)
    board.set_piece_at(chess.D5, chess.Piece(chess.KNIGHT, chess.BLACK))

    assert piece_square_calc(board) < 0


def test_mirrored_knights_cancel():
    board = chess.Board(None)

    board.set_piece_at(chess.D4, chess.Piece(chess.KNIGHT, chess.WHITE))
    board.set_piece_at(chess.D5, chess.Piece(chess.KNIGHT, chess.BLACK))

    assert piece_square_calc(board) == 0

def test_advanced_white_pawn_scores_better():
    back_pawn = chess.Board(None)
    back_pawn.set_piece_at(chess.E2, chess.Piece(chess.PAWN, chess.WHITE))

    advanced_pawn = chess.Board(None)
    advanced_pawn.set_piece_at(chess.E5, chess.Piece(chess.PAWN, chess.WHITE))

    assert piece_square_calc(advanced_pawn) > piece_square_calc(back_pawn)


def test_white_and_black_mirrored_pawns_cancel():
    board = chess.Board(None)

    board.set_piece_at(chess.E4, chess.Piece(chess.PAWN, chess.WHITE))
    board.set_piece_at(chess.E5, chess.Piece(chess.PAWN, chess.BLACK))

    assert piece_square_calc(board) == 0

