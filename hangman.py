"""CodeAlpha Task 1 - Text-based Hangman Game."""
import random

WORDS = ["python", "internship", "keyboard", "variable", "function"]
MAX_WRONG = 6


def show_progress(word, guessed):
    """Return the word with unguessed letters hidden, e.g. p _ t h _ n"""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    guessed = set()      # all letters tried
    wrong = 0

    print("=== HANGMAN ===")
    print(f"Guess the word. You can make {MAX_WRONG} wrong guesses.\n")

    while wrong < MAX_WRONG:
        print("Word:", show_progress(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        print("Guessed so far:", " ".join(sorted(guessed)) or "-")

        guess = input("Enter a letter: ").strip().lower()

        # --- input validation ---
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly ONE letter.\n")
            continue
        if guess in guessed:
            print("You already tried that letter.\n")
            continue

        guessed.add(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong += 1
            print("Wrong!\n")

        # win check: every letter of the word has been guessed
        if all(letter in guessed for letter in word):
            print("Word:", show_progress(word, guessed))
            print("Congratulations, you won!")
            return

    print(f"Game over! The word was '{word}'.")


if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
