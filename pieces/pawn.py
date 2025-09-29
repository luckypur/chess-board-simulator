from .base_piece import ChessPiece

class Pawn(ChessPiece):
    def possible_moves(self):
        moves = []
        # Can be placed on rows 2–8, but move only from 2–7
        if 2 <= self.row <= 7 and self.is_valid(self.row + 1, self.col):
            moves.append(self.pos_to_cell(self.row + 1, self.col))
        return moves
