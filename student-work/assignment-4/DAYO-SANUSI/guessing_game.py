#!/usr/bin/env python3
"""A tiny number-guessing game that runs inside a container."""

import random
import sys


def play_round(low=1, high=100):
    secret = random.randint(low, high)
    attempts = 0
    print(f"\nI'm thinking of a number between {low} and {high}. Can you guess it?")

    while True:
        try:
            guess = int(input("Your guess: ").strip())
        except (EOFError, KeyboardInterrupt):
            print("\nNo input received. Bye!")
            return False
        except ValueError:
            print("Please enter a whole number.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! You got it in {attempts} attempt(s).")
            return True


def main():
    print("=" * 44)
    print("   Welcome to Dayo's Number Guessing Game")
    print("=" * 44)

    while True:
        play_round()
        try:
            again = input("\nPlay again? [y/N]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            again = "n"
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            return 0


if __name__ == "__main__":
    sys.exit(main())
