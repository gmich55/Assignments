import tkinter as tk

ROWS = 6
COLS = 7
SIZE = 70
EMPTY = "."
PLAYERS = ["X", "O"]
COLORS = {"X": "#e24b4a", "O": "#ef9f27", EMPTY: "white"}

def make_board():
    board = []
    for r in range(ROWS):
        board.append([EMPTY] * COLS)
    return board

def drop(board, col, sym):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            board[r][col] = sym
            return True
    return False

def check_win(board, s):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if board[r][c] == s and board[r][c+1] == s and board[r][c+2] == s and board[r][c+3] == s:
                return [(r, c), (r, c+1), (r, c+2), (r, c+3)]
    for r in range(ROWS - 3):
        for c in range(COLS):
            if board[r][c] == s and board[r+1][c] == s and board[r+2][c] == s and board[r+3][c] == s:
                return [(r, c), (r+1, c), (r+2, c), (r+3, c)]
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if board[r][c] == s and board[r+1][c+1] == s and board[r+2][c+2] == s and board[r+3][c+3] == s:
                return [(r, c), (r+1, c+1), (r+2, c+2), (r+3, c+3)]
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if board[r][c] == s and board[r-1][c+1] == s and board[r-2][c+2] == s and board[r-3][c+3] == s:
                return [(r, c), (r-1, c+1), (r-2, c+2), (r-3, c+3)]
    return None

def is_full(board):
    for c in range(COLS):
        if board[0][c] == EMPTY:
            return False
    return True

class ConnectFour:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four")
        self.score = {"X": 0, "O": 0, "draw": 0}
        self.status = tk.Label(root, font=("Arial", 16))
        self.status.pack(pady=5)
        self.msg = tk.Label(root, font=("Arial", 11), fg="darkorange")
        self.msg.pack()
        self.canvas = tk.Canvas(root, width=COLS * SIZE, height=ROWS * SIZE, bg="#185fa5")
        self.canvas.pack(padx=10)
        self.canvas.bind("<Button-1>", self.click)
        nums = tk.Frame(root)
        nums.pack()
        for c in range(COLS):
            tk.Label(nums, text=str(c + 1), width=SIZE // 8).pack(side="left")
        self.score_lbl = tk.Label(root, font=("Arial", 11))
        self.score_lbl.pack(pady=5)
        tk.Button(root, text="Play again", command=self.new_game).pack(pady=5)
        self.update_score()
        self.new_game()

    def new_game(self):
        self.board = make_board()
        self.turn = 0
        self.over = False
        self.msg.config(text="")
        self.status.config(text="Player X's turn", fg=COLORS["X"])
        self.draw()

    def draw(self, winner=None):
        self.canvas.delete("all")
        for r in range(ROWS):
            for c in range(COLS):
                x = c * SIZE
                y = r * SIZE
                color = COLORS[self.board[r][c]]
                self.canvas.create_oval(x + 6, y + 6, x + SIZE - 6, y + SIZE - 6, fill=color, outline="")
                if winner and (r, c) in winner:
                    self.canvas.create_oval(x + 14, y + 14, x + SIZE - 14, y + SIZE - 14, outline="white", width=3)

    def update_score(self):
        s = self.score
        self.score_lbl.config(text="X wins: " + str(s["X"]) + "    O wins: " + str(s["O"]) + "    Draws: " + str(s["draw"]))

    def click(self, event):
        if self.over:
            return
        col = event.x // SIZE
        if col < 0 or col >= COLS:
            return
        sym = PLAYERS[self.turn]
        self.msg.config(text="")
        if not drop(self.board, col, sym):
            self.msg.config(text="Column is full, player " + sym + " plays again")
            return
        winner = check_win(self.board, sym)
        self.draw(winner)
        if winner:
            self.status.config(text="Player " + sym + " wins!", fg=COLORS[sym])
            self.score[sym] += 1
            self.update_score()
            self.over = True
            return
        if is_full(self.board):
            self.status.config(text="It's a draw!", fg="black")
            self.score["draw"] += 1
            self.update_score()
            self.over = True
            return
        self.turn = 1 - self.turn
        nxt = PLAYERS[self.turn]
        self.status.config(text="Player " + nxt + "'s turn", fg=COLORS[nxt])

def main():
    root = tk.Tk()
    ConnectFour(root)
    root.mainloop()
main()