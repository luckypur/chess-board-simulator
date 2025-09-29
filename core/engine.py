from utils.errors import InvalidPieceError
from pieces.king import King
from pieces.queen import Queen
from pieces.pawn import Pawn
from utils.board_utils import validate_position

PIECE_REGISTRY = {
    "king": King,
    "queen": Queen,
    "pawn": Pawn,
}

class ChessEngine:
    def get_legal_moves(self, piece_name: str, position: str):
        validate_position(position)
        cls = PIECE_REGISTRY.get(piece_name.lower())
        if not cls:
            raise InvalidPieceError(f"Unknown piece: {piece_name}")
        piece = cls(position)
        return piece.possible_moves()
