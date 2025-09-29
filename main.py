from core.engine import ChessEngine
from utils.logger import get_logger
from utils.errors import InvalidInputFormatError, InvalidPieceError

logger = get_logger()

def main():
    engine = ChessEngine()
    input_str = input("Enter piece and position (e.g., 'King at E4'): ")
    try:
        logger.info(f"User input: {input_str}")
        parts = input_str.strip().split()
        if len(parts) != 3 or parts[1].lower() != "at":
            raise InvalidInputFormatError("Expected format: '<Piece> at <Position>'")
        piece_name = parts[0]
        position = parts[2].upper()
        moves = engine.get_legal_moves(piece_name, position)
        logger.info(f"Legal moves: {sorted(moves)}")
        print("Possible moves:", sorted(moves))
    except (InvalidInputFormatError, InvalidPieceError) as e:
        logger.warning(f"Input Error: {e}")
        print(f"Input Error: {e}")
    except Exception as e:
        logger.exception("Unexpected Error")
        print("Unexpected Error:", e)

if __name__ == "__main__":
    main()
