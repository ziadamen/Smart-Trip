from .greedy import greedy_plan
from .backtracking import backtracking_plan

def compare_algorithms(attractions, budget, available_time):
    greedy = greedy_plan(attractions, budget, available_time)
    backtracking = backtracking_plan(attractions, budget, available_time)
    return {
        "greedy": greedy,
        "backtracking": backtracking,
        "score_difference": backtracking["total_score"] - greedy["total_score"],
        "recommendation": "backtracking" if backtracking["is_optimal"] and backtracking["total_score"] >= greedy["total_score"] else "greedy"
    }
