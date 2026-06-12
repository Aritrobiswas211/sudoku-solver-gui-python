import tkinter as tk
from tkinter import messagebox


# ---------- Sudoku Logic ----------

def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None


def is_valid(board, row, col, num):

    # Row
    for x in range(9):
        if board[row][x] == num:
            return False

    # Column
    for x in range(9):
        if board[x][col] == num:
            return False

    # 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):

    empty = find_empty(board)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):

        if is_valid(board, row, col, num):

            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False


# ---------- GUI Functions ----------

def get_board():

    board = []

    try:
        for i in range(9):

            row = []

            for j in range(9):

                value = entries[i][j].get()

                if value == "":
                    row.append(0)
                else:

                    num = int(value)

                    if num < 1 or num > 9:
                        raise ValueError

                    row.append(num)

            board.append(row)

        return board

    except ValueError:

        messagebox.showerror(
            "Error",
            "Please enter numbers between 1 and 9 only."
        )

        return None


def auto_solve():

    board = get_board()

    if board is None:
        return

    if solve(board):

        for i in range(9):
            for j in range(9):

                entries[i][j].delete(0, tk.END)
                entries[i][j].insert(0, str(board[i][j]))

        messagebox.showinfo(
            "Success",
            "Sudoku solved successfully!"
        )

    else:

        messagebox.showerror(
            "Error",
            "No solution exists."
        )


def clear_board():

    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)


# ---------- GUI ----------

root = tk.Tk()
root.title("Sudoku Solver")
root.geometry("500x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Sudoku Solver",
    font=("Arial", 20, "bold")
)

title.pack(pady=15)

frame = tk.Frame(root)
frame.pack()

entries = []

for i in range(9):

    row = []

    for j in range(9):

        entry = tk.Entry(
            frame,
            width=3,
            font=("Arial", 20),
            justify="center"
        )

        entry.grid(
            row=i,
            column=j,
            padx=2,
            pady=2
        )

        row.append(entry)

    entries.append(row)


button_frame = tk.Frame(root)
button_frame.pack(pady=20)

solve_button = tk.Button(
    button_frame,
    text="Auto Solve",
    font=("Arial", 14),
    bg="lightgreen",
    width=12,
    command=auto_solve
)

solve_button.grid(row=0, column=0, padx=10)


clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 14),
    bg="lightcoral",
    width=12,
    command=clear_board
)

clear_button.grid(row=0, column=1, padx=10)


root.mainloop()