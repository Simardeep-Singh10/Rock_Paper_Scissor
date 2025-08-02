import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("700x550")

        self.options = [
            """
      _______
  ---'   ____)
        (_____)
        (_____)
        (____)
  ---.__(___)
  """,
            """
       _______
  ---'    ____)____
             ______)
            _______)
           _______)
  ---.__________)
  """,
            """
      _______
  ---'   ____)____
            ______)
         __________)
        (____)
  ---.__(___)
  """
        ]

        self.choices = ["Rock", "Paper", "Scissor"]

        self.label = tk.Label(self.root, text="Choose Rock, Paper or Scissor", font=("Arial", 16))
        self.label.pack(pady=20)

        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(pady=10)

        for i, choice in enumerate(self.choices):
            btn = tk.Button(self.button_frame, text=choice, width=12, height=2,
                            font=("Arial", 12), command=lambda i=i: self.play(i))
            btn.grid(row=0, column=i, padx=15)

        self.result_text = tk.Text(self.root, height=20, width=80, font=("Courier", 10))
        self.result_text.pack(pady=10)
        self.result_text.config(state=tk.DISABLED)

        # Resized and spaced Play Again button
        self.play_again_frame = tk.Frame(self.root)
        self.play_again_frame.pack(pady=10)

        self.play_again_btn = tk.Button(
            self.play_again_frame, text="Play Again", font=("Arial", 14),
            width=20, height=2, command=self.reset_game, state=tk.DISABLED
        )
        self.play_again_btn.pack()

    def play(self, user_choice):
        comp_choice = random.randint(0, 2)
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)

        self.result_text.insert(tk.END, f"Your Choice: {self.choices[user_choice]}\n{self.options[user_choice]}\n")
        self.result_text.insert(tk.END, f"Computer's Choice: {self.choices[comp_choice]}\n{self.options[comp_choice]}\n")

        if user_choice == comp_choice:
            result = "It's a Tie-Breaker!"
        elif (user_choice == 0 and comp_choice == 2) or \
             (user_choice == 1 and comp_choice == 0) or \
             (user_choice == 2 and comp_choice == 1):
            result = "You Win *v*"
        else:
            result = "Oh! Computer Wins"

        self.result_text.insert(tk.END, f"\nResult: {result}")
        self.result_text.config(state=tk.DISABLED)
        self.play_again_btn.config(state=tk.NORMAL)

    def reset_game(self):
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state=tk.DISABLED)
        self.play_again_btn.config(state=tk.DISABLED)

if __name__ == '__main__':
    root = tk.Tk()
    app = RockPaperScissorsGUI(root)
    root.mainloop()
