from abc import ABC, abstractmethod

class ChessPiece(ABC):
    def __init__(self, position: str):
        self.position = position
        self.row = int(position[1])
        self.col = ord(position[0].upper()) - ord('A') + 1

    def is_valid(self, r, c):
        return 1 <= r <= 8 and 1 <= c <= 8

    def pos_to_cell(self, r, c):
        return f"{chr(c + ord('A') - 1)}{r}"

    @abstractmethod
    def possible_moves(self):
        pass
