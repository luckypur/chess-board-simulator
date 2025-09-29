import unittest
from core.engine import ChessEngine

class TestChessEngine(unittest.TestCase):
    """
    Unit tests for the ChessEngine class.

    This test suite verifies the correctness of legal move generation for various chess pieces:
    - King: Ensures the king can move to adjacent squares.
    - Queen: Checks the queen's ability to move across the board.
    - Pawn: Validates pawn's forward movement and edge-case behavior when on the last rank.
    """
    def setUp(self):
        self.engine = ChessEngine()

    def test_king_moves(self):
        moves = self.engine.get_legal_moves("King", "E4")
        self.assertIn("D4", moves)

    def test_queen_moves(self):
        moves = self.engine.get_legal_moves("Queen", "D1")
        self.assertIn("D8", moves)

    def test_pawn_move(self):
        moves = self.engine.get_legal_moves("Pawn", "G2")
        self.assertEqual(moves, ["G3"])

    def test_pawn_row8_no_move(self):
        moves = self.engine.get_legal_moves("Pawn", "A8")
        self.assertEqual(moves, [])

if __name__ == "__main__":
    unittest.main()
