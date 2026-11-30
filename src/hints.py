from src.ranking import rank_guesses


def smart_hint(solver, attempts_left):

    candidates = solver.get_candidates()

    if not candidates:
        return None

    if len(candidates) == 1:
        return candidates[0]

    if attempts_left == 1:
        return candidates[0]

    if attempts_left <= 4:
        ranked = rank_guesses(candidates, candidates)
        return ranked[0][0]

    return solver.recommend_guess()


def easy_hint(solver):

    candidates = solver.get_candidates()

    if not candidates:
        return None

    return candidates[0]


def show_candidates(solver, limit=5):

    return solver.get_candidates()[:limit]
