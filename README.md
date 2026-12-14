# Smart Trip — Intelligent Travel Itinerary Planner

A university Problem Solving project that selects tourist attractions within a budget and time limit using **Greedy** and **Recursive Backtracking**.

## Features
- 30 sample attractions across Cairo, Giza, Alexandria, Luxor and Aswan.
- User inputs for destination, budget, time and attraction categories.
- Manually implemented Greedy heuristic and recursive include/exclude Backtracking.
- Side-by-side algorithm metrics measured at runtime.
- Interactive Leaflet map using OpenStreetMap.
- Flask JSON API and pytest tests.

## Optimization model
For each attraction `i`, let `x_i` be 1 if selected and 0 otherwise.

Maximize `Σ(value_i * x_i)`

Subject to:
- `Σ(cost_i * x_i) <= budget`
- `Σ(duration_i * x_i) <= available_time`
- `x_i ∈ {0,1}`

Travel time between attractions is not included in this first version.

## Algorithms
### Greedy
Sort attractions by a value/resource priority score and select each attraction when it fits the remaining budget and time. Sorting takes `O(n log n)`; scanning takes `O(n)`. This is a heuristic and is not guaranteed to find the global optimum.

### Recursive Backtracking
For every attraction, recursively explore two choices: include it if constraints permit, or exclude it. The algorithm keeps the feasible selection with the highest total value. Worst-case time is `O(2^n)` and recursion stack space is `O(n)`. A state limit prevents runaway execution; if reached, the API marks the answer as incomplete and does not claim optimality.

## Setup
Python 3.10+ recommended.

### Windows PowerShell
```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

### Run tests
```powershell
pytest -q
```

## API
- `GET /api/health`
- `GET /api/destinations`
- `GET /api/attractions?city=Cairo`
- `POST /api/plan`

Example POST body:
```json
{
  "city": "Cairo",
  "budget": 1500,
  "available_time": 8,
  "categories": ["Historical", "Museum", "Nature"],
  "strategy": "compare"
}
```

## Dataset note
Attraction costs, ratings and values are illustrative sample data for a university demo. They are not live ticket prices or official ratings.

## Limitations / future work
- Add estimated travel time between attractions as a further constraint.
- Replace sample prices with verified current ticket information.
- Add road-routing service for actual driving/walking routes.
- Add persistent user accounts and saved itineraries.
- Add a richer attraction image collection.
