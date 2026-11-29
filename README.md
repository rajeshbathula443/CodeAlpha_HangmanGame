# Hangman Game (Python)

## Internship Task
Create a simple console-based Hangman game where the player guesses a hidden word one letter at a time.


## Features
- Selects a random word from five predefined words.
- Displays hidden letters as underscores.
- Accepts one letter per guess.
- Tracks incorrect guesses (maximum of 6).
- Prevents invalid inputs and repeated guesses.
- Announces win or game over.

## Concepts Used
`random`, `while` loop, `if-else`, strings, lists, input/output.

## Requirements
- Python 3 installed.

## How to Run
1. Open a terminal in this project folder.
2. Run:
   ```bash
   python hangman.py
   ```

## Sample Output (example)
```text
================================
       HANGMAN GAME
================================
Guess the word one letter at a time.\nYou have 6 incorrect guesses allowed.\n
Word: _ _ _ _ _ _
Guessed letters: []
Wrong guesses: 0 / 6
Enter one letter: p
Correct guess!
```

The word and sample output can vary because the game chooses a random word each time.
