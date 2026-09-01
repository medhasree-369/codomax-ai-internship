"""
Python Mini Project - Number Guessing Game

Rules:
- The computer picks a random number in a range.
- The player has a limited number of attempts to guess it.
- After each guess, the game tells the player to go higher or lower.
- Tracks best score (fewest attempts) across rounds using a simple file.
"""

import random
import json
import os

SCORE_FILE = "best_score.json"


def load_best_score():
    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, "r") as f:
            return json.load(f).get("best_attempts")
    return None


def save_best_score(attempts):
    with open(SCORE_FILE, "w") as f:
        json.dump({"best_attempts": attempts}, f)


def play_round(lower=1, upper=100, max_attempts=7):
    secret_number = random.randint(lower, upper)
    attempts = 0

    print(f"\nI'm thinking of a number between {lower} and {upper}.")
    print(f"You have {max_attempts} attempts to guess it. Good luck!\n")

    while attempts < max_attempts:
        guess_input = input(f"Attempt {attempts + 1}/{max_attempts} - Your guess: ").strip()

        if not guess_input.isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess_input)
        attempts += 1

        if guess < lower or guess > upper:
            print(f"Stay within the range {lower}-{upper}.")
            continue

        if guess == secret_number:
            print(f"\n🎉 Correct! The number was {secret_number}.")
            print(f"You got it in {attempts} attempt(s).")
            return attempts

        elif guess < secret_number:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")

    print(f"\nOut of attempts! The number was {secret_number}.")
    return None


def main():
    print("=== Number Guessing Game ===")
    best_score = load_best_score()
    if best_score:
        print(f"Your current best score: {best_score} attempt(s)")

    while True:
        result = play_round()

        if result is not None:
            if best_score is None or result < best_score:
                best_score = result
                save_best_score(best_score)
                print(f"🏆 New best score: {best_score} attempt(s)!")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
