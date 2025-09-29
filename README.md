# ♟️ Chess Game Simulator (SOLID-Designed)

A Python console app simulating movement of Pawn, King, and Queen on an empty chess board. Designed for clarity, SOLID architecture, and easy extension.

## ✅ Key Assumptions

- The board is empty.
- All pieces are **white**.
- **Pawn** can be placed from rows 2 to 8, but can only **move from 2 to 7** (forward to row 8).
- No capture, no check/checkmate, no promotion.
- Input must follow the format: `"<Piece> at <Position>"`.

## ▶️ How to Run

```bash
python main.py
```

## ✅ Test

```bash
python tests/test_engine.py
```

## 🔧 Extend

Add new pieces by creating a class and registering it in `PIECE_REGISTRY` inside `engine.py`.
