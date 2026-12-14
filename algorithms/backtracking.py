import time

def backtracking_plan(attractions, budget, available_time, state_limit=2_000_000):
    """
    Exact 0/1 constrained selection by recursive include/exclude search.
    If state_limit is reached, the result is explicitly marked incomplete.
    """
    start = time.perf_counter()
    best = {"items": [], "cost": 0, "time": 0.0, "score": 0}
    current = []
    states = 0
    pruned = 0
    stopped = False

    # High-value-first ordering improves discovery speed but does not change correctness.
    items = sorted(attractions, key=lambda a: a["value"], reverse=True)

    def search(i, cost, duration, score):
        nonlocal states, pruned, stopped, best
        if states >= state_limit:
            stopped = True
            return
        states += 1

        if score > best["score"]:
            best = {"items": current.copy(), "cost": cost, "time": duration, "score": score}

        if i >= len(items):
            return

        # Safe feasibility pruning: neither branch can include this item if it exceeds a constraint.
        item = items[i]
        if cost + item["cost"] <= budget and duration + item["duration"] <= available_time:
            current.append(item)
            search(i + 1, cost + item["cost"], duration + item["duration"], score + item["value"])
            current.pop()
        else:
            pruned += 1

        if not stopped:
            search(i + 1, cost, duration, score)

    search(0, 0, 0.0, 0)
    elapsed = round((time.perf_counter()-start)*1000, 4)
    return {
        "selected_attractions": best["items"], "total_cost": best["cost"],
        "total_time": round(best["time"], 2), "total_score": best["score"],
        "remaining_budget": budget-best["cost"],
        "remaining_time": round(available_time-best["time"], 2),
        "execution_time_ms": elapsed, "explored_states": states,
        "pruned_branches": pruned, "is_optimal": not stopped,
        "state_limit_reached": stopped
    }
