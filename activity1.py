import tkinter as tk
import random

# function to play the game
def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(
        text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n\n{result}"
    )

# main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x250")

# heading
tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 14)).pack(pady=10)

# buttons
tk.Button(root, text="Rock", width=10, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=10, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=10, command=lambda: play("Scissors")).pack(pady=5)

# result display
result_label = tk.Label(root, text="", font=("Arial", 11))
result_label.pack(pady=15)

root.mainloop()