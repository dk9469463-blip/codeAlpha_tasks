# codeAlpha_tasks

# 🎮 Hangman Game

A simple command-line Hangman game built with pure Python — no external libraries or frameworks required.

---

## 📋 Description

Guess the hidden word one letter at a time before the hangman is fully drawn. You get **6 incorrect guesses** before it's game over. The word is randomly picked from a small predefined list each round.

---

## 🚀 How to Run

Make sure you have Python installed, then run:

```bash
python hangman.py
```

No installations needed. Works with Python 3.x out of the box.

---

## 🎮 How to Play

1. The game picks a random secret word and shows it as blanks (e.g. `_ _ _ _ _ _`)
2. Type one letter at a time and press Enter
3. If the letter is in the word, it gets revealed
4. If it's wrong, the hangman drawing grows
5. You win by guessing all letters before 6 wrong guesses
6. At the end, you can choose to play again

---

## 📁 Project Structure

```
hangman.py   ← the entire game in one file
README.md    ← you are here
```

---

## ⚙️ Features

- 5 predefined words chosen randomly each game
- 6 incorrect guesses allowed
- ASCII hangman art with 7 stages
- Input validation (no duplicates, no numbers, no multi-char input)
- Play again option after every round
- Fully commented code for easy understanding

---

## 🧠 Key Concepts Used

| Concept | How it's used |
|---|---|
| `random` | Randomly selects a word each game |
| `while` loop | Keeps the game running each round |
| `if-else` | Handles correct/incorrect guesses and validation |
| Strings | Masking the word with `_` characters |
| Lists | Storing the word pool and hangman art stages |

---

## 📝 Word List

The game currently uses these 5 words:

```
python, developer, hangman, keyboard, student
```

You can easily add more words by editing the `WORDS` list in `hangman.py`.

---

## 💡 Example Gameplay

```
========================================
       Welcome to HANGMAN!
========================================
The word has 6 letters. You have 6 incorrect guesses.

  +---+
      |
  ...

  Word: _ _ _ _ _ _
  Wrong guesses left: 6

  Enter a letter: p
  ✓  'p' is in the word!

  Word: p _ _ _ _ _
```

---

## 🛠️ Requirements

- Python 3.x
- No third-party libraries

---

## 👤 Author

Dileep kumar as a Python learning project.
