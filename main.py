
"""Main application for the Word Puzzle Solver."""

import random

from src.dictionary import load_words
from src.game import WordleGame
from src.ai_solver import WordleSolver
from src.hints import smart_hint, easy_hint, show_candidates


def display_feedback(guess, feedback):
    """Display the guess and its feedback."""

    colors = {
        "G": "🟩",
        "Y": "🟨",
        "B": "⬜"
    }

    print(" ".join(guess))
    print(" ".join(colors[result] for result in feedback))


def main():
    # Load the dictionary.
    words = load_words()

    if not words:
        print("No valid words found.")
        return

    # Randomly select a hidden word.
    answer = random.choice(words)

    # Initialize the game and AI solver.
    game = WordleGame(answer)
    solver = WordleSolver(words)

    print("\nWelcome to Word Puzzle Solver!")
    print("Guess the hidden five-letter word.")
    print("You have six attempts.")
    print("Type 'hint' for a smart AI recommendation.")
    print("Type 'easy' for a possible answer.")
    print("Type 'options' to see possible answers.")
    print("Type 'quit' to exit.")

    # Continue until the game finishes.
    while not game.finished:
        print(f"\nAttempt {game.attempts + 1}/{game.max_attempts}")

        guess = input("Enter your guess: ").strip().upper()

        # Exit the game.
        if guess == "QUIT":
            print("Thanks for playing our game!")
            return

        # Smart AI hint.
        if guess == "HINT":
            attempts_left = game.max_attempts - game.attempts

            print("Calculating AI recommendation...")
            recommendation = smart_hint(solver, attempts_left)

            if recommendation is None:
                print("No possible solutions.")
            else:
                print(f"AI recommendation: {recommendation}")

            continue

        # Easy AI hint.
        if guess == "EASY":
            recommendation = easy_hint(solver)

            if recommendation is None:
                print("No possible solutions.")
            else:
                print(f"Easy hint: {recommendation}")

            continue

        # Show remaining possible answers.
        if guess == "OPTIONS":
            candidates = show_candidates(solver)

            if not candidates:
                print("No possible solutions.")
            else:
                print("Possible answers:", ", ".join(candidates))

            continue

        # Validate the player's guess.
        if guess not in words:
            print("Please enter a valid five-letter word.")
            continue

        # Submit the guess and display feedback.
        feedback = game.submit_guess(guess)
        display_feedback(guess, feedback)

        # Update the AI's possible solutions.
        candidates = solver.update(guess, feedback)

        print(f"Possible solutions: {len(candidates)}")

        if len(candidates) == 0:
            print("No possible solutions remain.")
        elif len(candidates) == 1:
            print("AI has found one possible solution.")
        else:
            print("AI is narrowing down the possibilities.")

    # Display the final game result.
    if game.won:
        print("\nCongratulations! You won!")
    else:
        print(f"\nGame over! The answer was {answer}.")


if __name__ == "__main__":
    main()
