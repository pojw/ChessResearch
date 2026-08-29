

from chessresearch.evaluators.handcrafted.material import material_calc
from chessresearch.evaluators.base import EvaluationResult


def evaluate(board):
    total = 0 
    material = material_calc(board)


    total +=material 
    return EvaluationResult(
        total=total,
        material=material
    )

