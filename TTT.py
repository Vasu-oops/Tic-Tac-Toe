from tkinter import *

# Window setup
root = Tk()
root.title("Tic Tac Toe")
root.geometry("300x320")
root.resizable(False, False)

# Game variables
board = [""] * 9
current_player = "X"
buttons = []


def check_win():
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != "":
            return True

    return False


def disable_buttons():
    for button in buttons:
        button.config(state=DISABLED)


def button_click(index):
    global current_player

    if board[index] != "":
        return

    board[index] = current_player
    buttons[index].config(text=current_player)

    if check_win():
        status_label.config(text=f"{current_player} Wins!")
        disable_buttons()
        return

    if "" not in board:
        status_label.config(text="It's a Draw!")
        return

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

    status_label.config(text=f"{current_player}'s Turn")


def restart_game():
    global board, current_player

    board = [""] * 9
    current_player = "X"

    for button in buttons:
        button.config(text="", state=NORMAL)

    status_label.config(text="X's Turn")


# Board Frame
game_frame = Frame(root)
game_frame.pack()

for i in range(9):
    button = Button(
        game_frame,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )

    button.grid(row=i // 3, column=i % 3)
    buttons.append(button)

# Status text
status_label = Label(root, text="X's Turn", font=("Arial", 14))
status_label.pack(pady=5)

# Restart button
restart_button = Button(root, text="Restart", command=restart_game)
restart_button.pack()

root.mainloop()