# main.py

import tkinter as tk
from tkinter import messagebox
from ml_model import RPSModel
from game_logic import get_result, score

# GUI Setup
root = tk.Tk()
root.title("Rock, Paper, Scissors - ML Edition")
root.geometry("400x400")
root.config(bg="#f0f0f0")

# Model instance
rps_model = RPSModel()

# --- Game Functions ---
def play(player_move):
    rps_model.update_model()
    bot_move = rps_model.predict_move()
    result = get_result(player_move, bot_move)

    rps_model.add_to_history(player_move)

    bot_label.config(text=f"🤖 Bot played: {bot_move}")
    result_label.config(text=f"🧠 Result: {result}")
    score_label.config(
        text=f"Wins: {score['wins']} | Losses: {score['losses']} | Ties: {score['ties']}"
    )

def on_exit():
    rps_model.save_model()
    messagebox.showinfo("Goodbye", "Thanks for playing!\nModel saved.")
    root.destroy()

# --- GUI Elements ---

tk.Label(root, text="Rock, Paper, Scissors", font=("Helvetica", 18, "bold"), bg="#f0f0f0").pack(pady=10)

button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)

tk.Button(button_frame, text="🪨 Rock", width=10, command=lambda: play('rock')).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="📄 Paper", width=10, command=lambda: play('paper')).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="✂️ Scissors", width=10, command=lambda: play('scissors')).grid(row=0, column=2, padx=10)

bot_label = tk.Label(root, text="🤖 Bot played: ", font=("Helvetica", 14), bg="#f0f0f0")
bot_label.pack(pady=10)

result_label = tk.Label(root, text="🧠 Result: ", font=("Helvetica", 14), bg="#f0f0f0")
result_label.pack(pady=10)

score_label = tk.Label(root, text="Wins: 0 | Losses: 0 | Ties: 0", font=("Helvetica", 12), bg="#f0f0f0")
score_label.pack(pady=10)

tk.Button(root, text="Exit & Save", command=on_exit, bg="#d9534f", fg="white").pack(pady=20)

root.protocol("WM_DELETE_WINDOW", on_exit)
root.mainloop()
