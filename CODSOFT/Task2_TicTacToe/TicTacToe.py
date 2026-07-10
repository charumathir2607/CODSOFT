import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("AI Tic Tac Toe")
root.geometry("400x500")
root.config(bg="#222222")

board = [""] * 9
buttons = []

human = "X"
ai = "O"

def check_winner(state):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for combo in wins:
        a,b,c = combo
        if state[a] == state[b] == state[c] and state[a] != "":
            return state[a]

    if "" not in state:
        return "Tie"

    return None

def minimax(state, depth, is_max):
    result = check_winner(state)

    if result == ai:
        return 1

    if result == human:
        return -1

    if result == "Tie":
        return 0

    if is_max:
        best = -100

        for i in range(9):
            if state[i] == "":
                state[i] = ai
                score = minimax(state, depth+1, False)
                state[i] = ""
                best = max(score, best)

        return best

    else:
        best = 100

        for i in range(9):
            if state[i] == "":
                state[i] = human
                score = minimax(state, depth+1, True)
                state[i] = ""
                best = min(score, best)

        return best

def ai_move():
    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == "":
            board[i] = ai
            score = minimax(board, 0, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = ai
        buttons[move]["text"] = ai
        buttons[move]["state"] = "disabled"

    check_game()

def check_game():
    winner = check_winner(board)

    if winner == human:
        messagebox.showinfo("Game Over", "You Win!")
        disable_all()

    elif winner == ai:
        messagebox.showinfo("Game Over", "AI Wins!")
        disable_all()

    elif winner == "Tie":
        messagebox.showinfo("Game Over", "It's a Draw!")
        disable_all()

def disable_all():
    for b in buttons:
        b["state"] = "disabled"

def player_move(index):
    if board[index] == "":
        board[index] = human
        buttons[index]["text"] = human
        buttons[index]["state"] = "disabled"

        winner = check_winner(board)

        if winner is None:
            ai_move()
        else:
            check_game()

def restart():
    global board
    board = [""] * 9

    for b in buttons:
        b.config(text="", state="normal")

title = tk.Label(
    root,
    text="AI Tic Tac Toe",
    font=("Arial", 24, "bold"),
    bg="#222222",
    fg="white"
)

title.pack(pady=20)

frame = tk.Frame(root, bg="#222222")
frame.pack()

for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 24, "bold"),
        width=5,
        height=2,
        bg="#444444",
        fg="white",
        command=lambda i=i: player_move(i)
    )

    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

restart_btn = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 16),
    command=restart,
    bg="#00AA55",
    fg="white"
)

restart_btn.pack(pady=30)

root.mainloop()