import time

def greedy_plan(attractions, budget, available_time):
    """Fast heuristic: rank by value per combined cost/time burden."""
    start = time.perf_counter()
    ranked = sorted(
        attractions,
        key=lambda a: a["value"] / (1 + a["cost"] / max(budget, 1) + a["duration"] / max(available_time, 1)),
        reverse=True,
    )
    chosen, spent, used, score, examined = [], 0, 0.0, 0, 0
    for item in ranked:
        examined += 1
        if spent + item["cost"] <= budget and used + item["duration"] <= available_time:
            chosen.append(item)
            spent += item["cost"]
            used += item["duration"]
            score += item["value"]
    return {
        "selected_attractions": chosen, "total_cost": spent, "total_time": round(used, 2),
        "total_score": score, "remaining_budget": budget-spent,
        "remaining_time": round(available_time-used, 2),
        "execution_time_ms": round((time.perf_counter()-start)*1000, 4),
        "explored_states": examined, "is_optimal": False
    }
