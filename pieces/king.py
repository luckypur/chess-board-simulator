from .base_piece import ChessPiece

class King(ChessPiece):
    def possible_moves(self):
        moves = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = self.row + dr, self.col + dc
                if self.is_valid(nr, nc):
                    moves.append(self.pos_to_cell(nr, nc))
        return moves
