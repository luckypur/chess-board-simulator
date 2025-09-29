from .base_piece import ChessPiece

class Queen(ChessPiece):
    def possible_moves(self):
        moves = []
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        for dr, dc in directions:
            for i in range(1, 8):
                nr, nc = self.row + dr*i, self.col + dc*i
                if self.is_valid(nr, nc):
                    moves.append(self.pos_to_cell(nr, nc))
                else:
                    break
        return moves
