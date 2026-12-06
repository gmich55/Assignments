ROWS = 6
COLS = 7
EMPTY = "."
PLAYERS = ["X", "O"]

def nb():
    b = []
    for r in range(ROWS):
        b.append([EMPTY] * COLS)
    return b

def sb(b):
    print()
    for row in b:
        print(" ".join(row))
    print("1 2 3 4 5 6 7")
    print()

def drop(b, col, sym):
    for r in range(ROWS - 1, -1, -1):
        if b[r][col] == EMPTY:
            b[r][col] = sym
            return True
    return False

def win(b, s):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if b[r][c] == s and b[r][c+1] == s and b[r][c+2] == s and b[r][c+3] == s:
                return True
    for r in range(ROWS - 3):
        for c in range(COLS):
            if b[r][c] == s and b[r+1][c] == s and b[r+2][c] == s and b[r+3][c] == s:
                return True
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if b[r][c] == s and b[r+1][c+1] == s and b[r+2][c+2] == s and b[r+3][c+3] == s:
                return True
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if b[r][c] == s and b[r-1][c+1] == s and b[r-2][c+2] == s and b[r-3][c+3] == s:
                return True
    return False

def full(b):
    for c in range(COLS):
        if b[0][c] == EMPTY:
            return False
    return True

def gc(sym):
    while True:
        ans = input("Player " + sym + ", choose column (1-7): ")
        if ans in ["1", "2", "3", "4", "5", "6", "7"]:
            return int(ans) - 1
        print("Invalid column, try again.")

def play():
    b = nb()
    turn = 0
    while True:
        sb(b)
        sym = PLAYERS[turn]
        col = gc(sym)
        if not drop(b, col, sym):
            print("Column is full, play again.")
            continue
        if win(b, sym):
            sb(b)
            print("Player " + sym + " wins!")
            break
        if full(b):
            sb(b)
            print("It's a draw!")
            break
        turn = 1 - turn

def main():
    play()

main()