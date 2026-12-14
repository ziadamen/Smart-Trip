from algorithms.greedy import greedy_plan
from algorithms.backtracking import backtracking_plan

def sample():
    return [
        {"id":1,"name":"A","cost":5,"duration":2,"value":8},
        {"id":2,"name":"B","cost":4,"duration":2,"value":7},
        {"id":3,"name":"C","cost":6,"duration":3,"value":10},
    ]

def test_backtracking_finds_best_feasible_combination():
    result = backtracking_plan(sample(), budget=10, available_time=4)
    assert result["is_optimal"] is True
    assert result["total_score"] == 15
    assert result["total_cost"] <= 10
    assert result["total_time"] <= 4

def test_greedy_respects_constraints():
    result = greedy_plan(sample(), budget=10, available_time=4)
    assert result["total_cost"] <= 10
    assert result["total_time"] <= 4

def test_empty_input():
    result = backtracking_plan([], budget=100, available_time=5)
    assert result["selected_attractions"] == []
    assert result["total_score"] == 0

def test_exact_budget_and_time():
    result = backtracking_plan([{"id":1,"name":"X","cost":10,"duration":3,"value":5}], 10, 3)
    assert result["total_score"] == 5
