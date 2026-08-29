import chess

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
}

board = chess.Board()

def material_calc(board):
    total = 0 
    for piece_type, value in PIECE_VALUES.items():
        total += len(board.pieces(piece_type,chess.WHITE))*value
        total -= len(board.pieces(piece_type,chess.BLACK))*value

    print(total)
    return total

