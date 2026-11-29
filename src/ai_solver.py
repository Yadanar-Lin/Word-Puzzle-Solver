from src.solver import filter_candidates
from src.ranking import rank_guesses
from collections import Counter


class WordleSolver:
    def __init__(self, candidates, allowed_guesses=None):
        self.candidates = sorted(set(
            word.upper() for word in candidates
        ))

        self.allowed_guesses = (
            sorted(set(word.upper() for word in allowed_guesses))
            if allowed_guesses is not None
            else self.candidates.copy()
        )

        self.history = []

    def update(self, guess, feedback):
        guess = guess.upper()

        self.history.append((guess, feedback.copy()))

        self.candidates = filter_candidates(
            self.candidates,
            guess,
            feedback
        )

        return self.candidates

    
    def recommend_guess(self):
        if not self.candidates:
            return None

        if len(self.candidates) == 1:
            return self.candidates[0]

        guess_pool = self.allowed_guesses

        if len(guess_pool) > 500:
            letter_frequency = Counter(
                letter
                for word in self.candidates
                for letter in set(word)
            )

            guess_pool = sorted(
                guess_pool,
                key=lambda word: (
                    -sum(letter_frequency[c] for c in set(word)),
                    word
                )
            )[:100]

        ranked = rank_guesses(self.candidates, guess_pool)

        return ranked[0][0]


    def get_candidates(self):
        return self.candidates.copy()
