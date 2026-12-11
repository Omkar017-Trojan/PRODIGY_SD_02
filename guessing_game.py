#!/usr/bin/env python3
"""
Guessing Game with Proximity Clues
A number guessing game where the program provides hints about how close the guess is.
"""

import random
import tkinter as tk
from tkinter import ttk


class GuessingGameGUI:
    """GUI application for the number guessing game."""
    
    # Game settings
    MIN_NUMBER = 1
    MAX_NUMBER = 100
    
    # Proximity thresholds
    CLOSE_THRESHOLD = 5    # "You're Close!" when within this range
    WARM_THRESHOLD = 15  # "Getting warmer" when within this range
    
    def __init__(self, root):
        """Initialize the game state and create widgets."""
        self.root = root
        self.attempts = 0
        self.target = None
        
        self.root.title("Number Guessing Game")
        self.root.geometry("450x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        self.create_widgets()
        self.generate_number()
    
    def create_widgets(self):
        """Create and arrange all widgets in the window."""
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="20 15 20 15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title label
        title_label = ttk.Label(
            main_frame,
            text="Number Guessing Game",
            font=("Helvetica", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        # Instructions label
        instructions = (
            f"Guess a number between {self.MIN_NUMBER} and {self.MAX_NUMBER}\n"
            "Press Enter or click GUESS after each attempt"
        )
        ttk.Label(
            main_frame,
            text=instructions,
            font=("Helvetica", 10),
            foreground="#666666"
        ).grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Your Guess", padding="10")
        input_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Guess entry
        ttk.Label(input_frame, text="Enter number:").grid(
            row=0, column=0, sticky=tk.W, padx=(0, 5)
        )
        self.guess_var = tk.StringVar()
        self.guess_entry = ttk.Entry(
            input_frame,
            textvariable=self.guess_var,
            width=15,
            font=("Helvetica", 12),
            justify="center"
        )
        self.guess_entry.grid(row=0, column=1, padx=(0, 10))
        self.guess_entry.focus()
        
        # Guess button
        self.guess_btn = ttk.Button(
            input_frame,
            text="GUESS",
            command=self.check_guess,
            width=10
        )
        self.guess_btn.grid(row=0, column=2)
        
        # Feedback section
        feedback_frame = ttk.LabelFrame(main_frame, text="Feedback", padding="10")
        feedback_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Feedback label - larger display
        self.feedback_var = tk.StringVar(value="Welcome! Guess a number between 1-100")
        self.feedback_label = ttk.Label(
            feedback_frame,
            textvariable=self.feedback_var,
            font=("Helvetica", 12, "bold"),
            foreground="#333333",
            wraplength=400,
            justify="center",
            anchor="center"
        )
        self.feedback_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        # Attempts counter
        self.attempts_var = tk.StringVar(value="Attempts: 0")
        ttk.Label(
            feedback_frame,
            textvariable=self.attempts_var,
            font=("Helvetica", 11),
            foreground="#666666"
        ).grid(row=1, column=0, columnspan=3)
        
        # Button section
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=10)
        
        self.new_game_btn = ttk.Button(
            button_frame,
            text="NEW GAME",
            command=self.reset_game,
            width=12
        )
        self.new_game_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.exit_btn = ttk.Button(
            button_frame,
            text="EXIT",
            command=self.root.destroy,
            width=12
        )
        self.exit_btn.grid(row=0, column=1)
        
        # Bind Enter key to check guess
        self.guess_entry.bind("<Return>", lambda e: self.check_guess())
        self.root.bind("<Return>", lambda e: self.check_guess())
    
    def generate_number(self):
        """Generate a new random target number."""
        self.target = random.randint(self.MIN_NUMBER, self.MAX_NUMBER)
        self.attempts = 0
        self.update_attempts_display()
    
    def get_hint(self, guess):
        """
        Generate feedback message based on how close the guess is.
        
        Returns:
            str: Feedback message with proximity hint and direction
        """
        diff = abs(guess - self.target)
        
        if diff == 0:
            return "🎉 Correct! You guessed it!", "success"
        elif diff <= self.CLOSE_THRESHOLD:
            # Very close - "You're Close!" clue
            direction = "Too High" if guess > self.target else "Too Low"
            if guess > self.target:
                return f"🔥 You're Close! {direction}", "close"
            else:
                return f"🔥 You're Close! {direction}", "close"
        elif diff <= self.WARM_THRESHOLD:
            # Getting warm
            direction = "Too High" if guess > self.target else "Too Low"
            return f"📍 Getting warmer... {direction}", "warm"
        else:
            # Cold - just the direction
            direction = "Too High" if guess > self.target else "Too Low"
            return direction, "cold"
    
    def check_guess(self):
        """Validate input, compare guess, and provide feedback."""
        guess_str = self.guess_var.get().strip()
        
        # Validate input
        if not guess_str:
            self.show_message("Please enter a number", "error")
            return
        
        try:
            guess = int(guess_str)
        except ValueError:
            self.show_message("Please enter a valid integer", "error")
            self.guess_entry.focus()
            return
        
        # Check range
        if guess < self.MIN_NUMBER or guess > self.MAX_NUMBER:
            self.show_message(
                f"Number must be between {self.MIN_NUMBER} and {self.MAX_NUMBER}",
                "error"
            )
            return
        
        # Increment attempts
        self.attempts += 1
        self.update_attempts_display()
        
        # Check guess
        hint, status = self.get_hint(guess)
        
        if status == "success":
            # Correct guess
            self.show_message(f"{hint}\n\nYour final score: {self.attempts} attempt(s)", "success")
            self.guess_entry.configure(state="disabled")
        else:
            # Wrong guess - show hint
            self.show_message(f"{hint}\nYou've tried {self.attempts} time(s)", status)
            self.guess_entry.delete(0, tk.END)
            self.guess_entry.focus()
        
        # Clear entry after guess
        self.guess_var.set("")
    
    def show_message(self, message, status):
        """
        Update the feedback label with appropriate styling.
        
        Args:
            message: Text to display
            status: "success", "close", "warm", "cold", or "error"
        """
        self.feedback_var.set(message)
        
        # Define colors for different status types
        colors = {
            "success": "#2e7d32",  # Green
            "close": "#ef6c00",    # Orange
            "warm": "#ffa000",    # Amber
            "cold": "#1565c0",     # Blue
            "error": "#c62828"     # Red (via default label style)
        }
        
        # Update foreground color
        if status != "error":
            self.feedback_label.configure(foreground=colors.get(status, "#333333"))
        else:
            self.feedback_label.configure(foreground=colors.get(status, "#333333"))
    
    def update_attempts_display(self):
        """Update the attempts counter display."""
        self.attempts_var.set(f"Attempts: {self.attempts}")
    
    def reset_game(self):
        """Reset the game for a new round."""
        self.attempts = 0
        self.update_attempts_display()
        self.guess_entry.configure(state="normal")
        self.guess_var.set("")
        self.feedback_var.set(f"🎯 New Game Started!\nGuess a number between {self.MIN_NUMBER}-{self.MAX_NUMBER}")
        self.feedback_label.configure(foreground="#333333")
        self.guess_entry.focus()
        self.generate_number()


def main():
    """Application entry point."""
    root = tk.Tk()
    app = GuessingGameGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()