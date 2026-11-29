from src.ai_solver import WordleSolver
from src.hints import smart_hint, easy_hint, show_candidates

def test_no_solution():
    solver = WordleSolver([])

    assert smart_hint(solver, 3) is None
    assert easy_hint(solver) is None
    assert show_candidates(solver) == []

def test_one_solution():
    solver = WordleSolver(["APPLE"])

    assert smart_hint(solver, 3) == "APPLE"
    assert easy_hint(solver) == "APPLE"
    assert show_candidates(solver) == ["APPLE"]

def test_early_smart_hint():
    solver = WordleSolver(["APPLE", "GRAPE", "PLANT"])

    assert smart_hint(solver, 6) == solver.recommend_guess()

def test_multiple_solutions():
    words = ["APPLE", "GRAPE", "PLANT"]
    solver = WordleSolver(words)

    assert smart_hint(solver, 3) in words

def test_final_attempt():
    words = ["APPLE", "GRAPE", "PLANT"]
    solver = WordleSolver(words)

    assert smart_hint(solver, 1) in words

def test_easy_hint():
    words = ["APPLE", "GRAPE", "PLANT"]
    solver = WordleSolver(words)

    assert easy_hint(solver) in words

def test_show_candidates():
    words = ["APPLE", "GRAPE", "PLANT",
             "WATER", "WRITE", "HOUSE"]

    solver = WordleSolver(words)

    assert len(show_candidates(solver)) == 5
    assert len(show_candidates(solver, 2)) == 2
