# Number Guessing Game

A Python GUI application where the user tries to guess a randomly generated number with proximity-based hints.

## Features

- Generates a random number between 1-100
- Provides proximity clues:
  - **🔥 You're Close!** - When within 5 of the target
  - **📍 Getting warmer...** - When within 15 of the target
  - **Too High** / **Too Low** - Direction hints
- Tracks number of attempts
- Visual feedback with color coding:
  - Green: Correct guess
  - Orange: Close proximity
  - Yellow: Warm proximity
  - Blue: Regular hints
  - Red: Errors
- Keyboard support (Enter to guess)
- Clean, modern UI

## Requirements

- Python 3.6+
- Tkinter (included with standard Python)

## Usage

```bash
python guessing_game.py
```

## How to Play

1. The computer picks a random number between 1-100
2. Enter your guess and press Enter or click GUESS
3. The game gives feedback:
   - "Too High" or "Too Low" - basic hint
   - "🔥 You're Close!" - within 5 of target
   - "📍 Getting warmer..." - within 15 of target
4. Keep guessing until you get it right
5. Click NEW GAME to play again

## Game Rules

- Guesses must be integers between 1-100
- Each guess counts as an attempt
- Attempts are tracked and displayed

## File Structure

```
guessing_game.py
├── Constants
│   ├── MIN_NUMBER = 1
│   ├── MAX_NUMBER = 100
│   ├── CLOSE_THRESHOLD = 5
│   └── WARM_THRESHOLD = 15
├── GuessingGameGUI Class
│   ├── __init__()          - Initialize game state
│   ├── create_widgets()    - Build UI
│   ├── generate_number()   - Create random target
│   ├── get_hint()          - Generate proximity-based feedback
│   ├── check_guess()       - Validate and process guess
│   ├── show_message()      - Update feedback with color
│   ├── reset_game()        - Start new round
│   └── update_attempts_display() - Track attempts
└── main()                   - Entry point
```

## Example Gameplay

```
Target: 43

Player guesses: 50
Feedback: 🔥 You're Close! Too High
Attempts: 1

Player guesses: 40
Feedback: 📍 Getting warmer... Too Low
Attempts: 2

Player guesses: 43
Feedback: 🎉 Correct! You guessed it!
Attempts: 3
```

## License

Built as part of Prodigy Infotech internship tasks.