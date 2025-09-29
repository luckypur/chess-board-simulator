from utils.errors import InvalidPositionError

def validate_position(pos_str: str):
    if len(pos_str) != 2 or pos_str[0].upper() not in "ABCDEFGH" or not pos_str[1].isdigit():
        raise InvalidPositionError(f"Invalid position: {pos_str}")
    row = int(pos_str[1])
    if not (1 <= row <= 8):
        raise InvalidPositionError(f"Invalid row: {row}")
