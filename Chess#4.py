def attacked_squares(board):
    white_att = [[False] * 8 for _ in range(8)]
    black_att = [[False] * 8 for _ in range(8)]

    def mark(r, c, is_white):
        if 0 <= r < 8 and 0 <= c < 8:
            if is_white:
                white_att[r][c] = True
            else:
                black_att[r][c] = True

    def slide(r, c, directions, is_white):
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                mark(nr, nc, is_white)
                if board[nr][nc] != " ":  # Any piece blocks further sliding along this ray
                    break
                nr += dr
                nc += dc

    rook_dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    bishop_dirs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                    (1, -2), (1, 2), (2, -1), (2, 1)]

    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if piece == " ":
                continue

            is_white = piece.isupper()
            p = piece.upper()

            if p == "K":
                for dr, dc in rook_dirs + bishop_dirs:
                    mark(r + dr, c + dc, is_white)
            elif p == "Q":
                slide(r, c, rook_dirs + bishop_dirs, is_white)
            elif p == "R":
                slide(r, c, rook_dirs, is_white)
            elif p == "B":
                slide(r, c, bishop_dirs, is_white)
            elif p == "N":
                for dr, dc in knight_moves:
                    mark(r + dr, c + dc, is_white)
            elif piece == "P":
                mark(r - 1, c - 1, True)
                mark(r - 1, c + 1, True)
            elif piece == "p":
                mark(r + 1, c - 1, False)
                mark(r + 1, c + 1, False)

    # Build the final 8x8 output matrix from the two boolean attack grids
    result = []
    for r in range(8):
        row = []
        for c in range(8):
            w = "W" if white_att[r][c] else " "
            b = "B" if black_att[r][c] else " "
            row.append(w + b)
        result.append(row)

    return result

###############################################################################
def print_result(title, res):
    print(f"=== {title} ===")
    for idx, row in enumerate(res):
        rank = 8 - idx
        formatted_row = " ".join(f"[{cell}]" for cell in row)
        print(f"{rank}  {formatted_row}")
    print("    a    b    c    d    e    f    g    h\n")

###############################################################################
# --- Test 1: Opening position after 1. e4 ---
board_1 = [
    ["r", "n", "b", "q", "k", "b", "n", "r"],
    ["p", "p", "p", "p", "p", "p", "p", "p"],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", "P", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    ["P", "P", "P", "P", " ", "P", "P", "P"],
    ["R", "N", "B", "Q", "K", "B", "N", "R"],
]

expected_1 = [
    ["  ", " B", " B", " B", " B", " B", " B", "  "],
    [" B", " B", " B", " B", " B", " B", " B", " B"],
    ["WB", " B", " B", " B", " B", " B", " B", " B"],
    ["  ", "W ", "  ", "W ", "  ", "W ", "  ", "W "],
    ["  ", "  ", "W ", "  ", "  ", "  ", "W ", "  "],
    ["W ", "W ", "W ", "W ", "W ", "W ", "W ", "W "],
    ["W ", "W ", "W ", "W ", "W ", "W ", "W ", "W "],
    ["  ", "W ", "W ", "W ", "W ", "W ", "W ", "  "],
]

out_1 = attacked_squares(board_1)
assert out_1 == expected_1, "Test 1 failed!"
print_result("Test 1 (Passed)", out_1)

###############################################################################
# --- Test 2: Mid-game position from prompt ---
board_2 = [
    ["r", " ", " ", " ", "r", " ", "k", " "],
    ["p", "p", " ", " ", " ", "p", "b", "p"],
    [" ", "q", "p", " ", "b", " ", "p", " "],
    [" ", " ", "B", " ", " ", " ", " ", " "],
    [" ", " ", "B", "P", " ", " ", " ", " "],
    ["Q", " ", "n", " ", " ", "N", " ", " "],
    ["P", " ", " ", " ", " ", "P", "P", "P"],
    [" ", " ", " ", "R", " ", "K", " ", "R"],
]

expected_2 = [
    [" B", " B", " B", " B", " B", "WB", " B", " B"],
    ["WB", " B", " B", " B", "WB", " B", " B", " B"],
    ["WB", "WB", " B", "W ", "WB", " B", " B", " B"],
    ["WB", "WB", "WB", "WB", "WB", " B", "W ", " B"],
    ["WB", "WB", " B", "WB", " B", "  ", " B", "W "],
    ["W ", "WB", "W ", "W ", "W ", "W ", "W ", "WB"],
    ["WB", "WB", "  ", "W ", "WB", "W ", "W ", "W "],
    ["W ", "WB", "W ", " B", "W ", "W ", "W ", "  "],
]

out_2 = attacked_squares(board_2)
assert out_2 == expected_2, "Test 2 failed!"
print_result("Test 2 (Passed)", out_2)
print("All tests passed successfully!")