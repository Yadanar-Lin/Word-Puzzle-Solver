from src.ranking import rank_guesses


def smart_hint(solver, attempts_left):
    """Recommend a guess based on the remaining attempts."""

    candidates = solver.get_candidates()

    # No possible solutions.
    if not candidates:
        return None

    # Only one possible solution.
    if len(candidates) == 1:
        return candidates[0]

    # Final attempt: recommend a possible answer.
    if attempts_left == 1:
        return candidates[0]

    # Later attempts: rank only remaining candidates.
    if attempts_left <= 4:
        ranked = rank_guesses(candidates, candidates)
        return ranked[0][0]

    # Early attempts: maximize information gain.
    return solver.recommend_guess()


def easy_hint(solver):
    """Recommend one of the remaining possible answers."""

    candidates = solver.get_candidates()

    if not candidates:
        return None

    return candidates[0]


def show_candidates(solver, limit=5):
    """Return up to five remaining possible answers."""

    return solver.get_candidates()[:limit]
