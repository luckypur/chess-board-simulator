class ChessError(Exception):
    pass

class InvalidPieceError(ChessError):
    pass

class InvalidPositionError(ChessError):
    pass

class InvalidInputFormatError(ChessError):
    pass
