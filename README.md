# Word Puzzle Solver

**CS 152 - Programming Paradigms | San José State University**

A Python-based Wordle-style game that combines constraint-based search, candidate elimination, and information theory to help users solve five-letter word puzzles.

## Project Overview

Word Puzzle Solver is an interactive game in which users have six attempts to guess a randomly selected five-letter word. After each valid guess, the game provides color-coded feedback:

- 🟩 Green: Correct letter in the correct position.
- 🟨 Yellow: Correct letter in the wrong position.
- ⬜ Gray: Letter does not appear in the answer.

An AI solver uses this feedback to eliminate inconsistent words, maintain a list of possible answers, and recommend informative guesses.

## Features

- Interactive Wordle-style gameplay with six attempts.
- Accurate feedback generation, including repeated-letter handling.
- Constraint-based candidate filtering after each guess.
- AI-powered guess recommendations using entropy ranking.
- Letter-frequency-based shortlisting to improve recommendation performance.
- Smart hints, easy hints, and remaining candidate display.
- Handling of zero, one, or multiple remaining candidates.

## AI Approach

The solver models the puzzle as a constraint-based search problem.

- **State:** Remaining candidate words and previous guess feedback.
- **Actions:** Select a word as the next guess.
- **Goal test:** Determine whether the guess matches the hidden answer.
- **Pruning:** Eliminate candidates that produce feedback inconsistent with previous guesses.

### Guess Recommendation

The AI uses Shannon entropy to estimate how much information a guess is expected to provide.

A guess is evaluated by grouping possible answers according to their feedback patterns. Guesses that divide the remaining candidates into more informative groups receive higher rankings.

To improve performance with large guess dictionaries, the solver first uses letter-frequency scoring to shortlist up to 100 promising guesses before applying entropy ranking. This is a heuristic optimization and does not guarantee the globally highest-entropy guess.

## Technologies

- Python 3
- Git and GitHub
- pytest
- Python data structures, including lists, sets, dictionaries, and counters
- Search strategies and information theory

## Installation and Setup

Clone the repository:

git clone https://github.com/Yadanar-Lin/Word-Puzzle-Solver.git
cd Word-Puzzle-Solver

### Install dependencies:

pip install -r requirements.txt

## Running the Game

### Start the application:

python3 main.py

### Available Commands

- hint : Get an AI-recommended guess.
- easy : Get one remaining possible answer.
- options : Display remaining possible answers.
- quit : Exit the game.

Hints and options do not consume a game attempt.

## Team

Yamini Karthik
Yadanar Lin

## References

- Russell, S., & Norvig, P. (2020). Artificial Intelligence: A Modern Approach (4th ed.). Pearson.
- Python Documentation
- dwyl/english-words — English word list used in the project.