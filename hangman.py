"""CodeAlpha Task 1: Text-based Hangman Game."""

import random

WORDS = ["python", "internship", "variable", "function", "developer"]
MAX_WRONG = 6

STAGES = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def display_word(word, guessed):
    """Return the word with unguessed letters hidden as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("=== HANGMAN ===")
    print(f"Guess the word one letter at a time. You can miss {MAX_WRONG} times.\n")

    while wrong < MAX_WRONG:
        print(STAGES[wrong])
        print("\nWord:", display_word(word, guessed))
        print("Guessed letters:", " ".join(sorted(guessed)) or "-")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        if all(letter in guessed for letter in word):
            print(f"\nCongratulations, you won! The word was '{word}'.")
            return

        guess = input("\nEnter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print(f"You already guessed '{guess}'.")
            continue

        guessed.add(guess)
        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(STAGES[MAX_WRONG])
    print(f"\nGame over! The word was '{word}'.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
