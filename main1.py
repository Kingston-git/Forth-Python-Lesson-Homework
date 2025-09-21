import random
import tkinter as tk

def play(player_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    if player_choice == computer_choice:
        result.set(f"Both chose {player_choice}. It's a tie!")
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result.set(f"You chose {player_choice}, Computer chose {computer_choice}. You win!")
    else:
        result.set(f"You chose {player_choice}, Computer chose {computer_choice}. Computer wins!")


root = tk.Tk()
root.title("Rock, Paper, Scissors Game")
root.geometry("300x250")

result = tk.StringVar()
result.set("Make your move!")

label = tk.Label(root, textvariable=result, wraplength=250, justify="center")
label.pack(pady=20)

tk.Button(root, text="Rock", width=12, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=12, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=12, command=lambda: play("Scissors")).pack(pady=5)

root.mainloop()
