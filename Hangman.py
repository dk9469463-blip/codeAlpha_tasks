import random  # Used to randomly pick a word from the list

# ─── Word List ────────────────────────────────────────────────────────────────
# 5 predefined words the game will randomly choose from
WORDS = ["python", "developer", "hangman", "keyboard", "student"]

# ─── Hangman ASCII Art Stages ─────────────────────────────────────────────────
# Each stage corresponds to one incorrect guess (0 = no mistakes, 6 = dead)
HANGMAN = [
    """
  +---+
      |
      |
      |
      |
      |
=========""",   # Stage 0 – no wrong guesses yet

    """
  +---+
  O   |
      |
      |
      |
      |
=========""",   # Stage 1 – head appears

    """
  +---+
  O   |
  |   |
      |
      |
      |
=========""",   # Stage 2 – body appears

    """
  +---+
  O   |
 /|   |
      |
      |
      |
=========""",   # Stage 3 – left arm added

    """
  +---+
  O   |
 /|\\  |
      |
      |
      |
=========""",   # Stage 4 – right arm added

    """
  +---+
  O   |
 /|\\  |
 /    |
      |
      |
=========""",   # Stage 5 – left leg added

    """
  +---+
  O   |
 /|\\  |
 / \\  |
      |
      |
=========""",   # Stage 6 – right leg added → game over
]


# ─── Main Game Function ───────────────────────────────────────────────────────
def play_hangman():

    # Pick a random word from the list
    word = random.choice(WORDS)

    # Set to store all letters the player has guessed so far
    guessed_letters = set()

    # Counter to track how many wrong guesses have been made
    incorrect_guesses = 0

    # Maximum number of wrong guesses allowed before losing
    max_incorrect = 6

    # Welcome banner
    print("\n" + "=" * 40)
    print("       Welcome to HANGMAN!")
    print("=" * 40)
    print(f"The word has {len(word)} letters. You have {max_incorrect} incorrect guesses.\n")

    # ── Game Loop ──────────────────────────────────────────────────────────────
    # Keep looping until the player runs out of wrong guesses
    while incorrect_guesses < max_incorrect:

        # Show the hangman drawing that matches the current wrong-guess count
        print(HANGMAN[incorrect_guesses])

        # Build the display string: show guessed letters, hide the rest with "_"
        display = " ".join(letter if letter in guessed_letters else "_" for letter in word)
        print(f"\n  Word: {display}")
        print(f"  Wrong guesses left: {max_incorrect - incorrect_guesses}")

        # Show all letters guessed so far (if any)
        if guessed_letters:
            print(f"  Letters guessed: {', '.join(sorted(guessed_letters))}")

        # ── Win Check ──────────────────────────────────────────────────────────
        # If every letter in the word has been guessed, the player wins
        if all(letter in guessed_letters for letter in word):
            print(f"\n🎉 You WON! The word was: '{word.upper()}'")
            break  # Exit the while loop immediately

        # ── Get Player Input ───────────────────────────────────────────────────
        guess = input("\n  Enter a letter: ").strip().lower()

        # Validate: must be exactly one alphabetic character
        if not guess or not guess.isalpha() or len(guess) != 1:
            print("  ⚠  Please enter a single letter.")
            continue  # Skip to the next iteration without counting as a guess

        # Validate: don't allow the same letter to be guessed twice
        if guess in guessed_letters:
            print(f"  ⚠  You already guessed '{guess}'. Try another.")
            continue

        # Record the guess
        guessed_letters.add(guess)

        # ── Check if Guess is Correct ──────────────────────────────────────────
        if guess in word:
            # Letter found in the word – good guess!
            print(f"  ✓  '{guess}' is in the word!")
        else:
            # Letter not in the word – increment the wrong-guess counter
            incorrect_guesses += 1
            print(f"  ✗  '{guess}' is NOT in the word.")

    else:
        # ── Lose Condition ─────────────────────────────────────────────────────
        # This else block runs when the while condition becomes False (6 wrong guesses)
        print(HANGMAN[max_incorrect])  # Show the fully drawn hangman
        print(f"\n💀 Game over! The word was: '{word.upper()}'")

    # ── Play Again Prompt ──────────────────────────────────────────────────────
    again = input("\n  Play again? (y/n): ").strip().lower()
    if again == "y":
        play_hangman()  # Restart the game recursively
    else:
        print("\n  Thanks for playing! Goodbye 👋\n")


# ─── Entry Point ──────────────────────────────────────────────────────────────
# Only runs when the script is executed directly (not when imported as a module)
if __name__ == "__main__":
    play_hangman()