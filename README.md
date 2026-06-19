# AI-Search-Algorithms
# 🤖 AI Search Algorithms — Local Search & Optimization

> Python implementations of Hill Climbing, Simulated Annealing, and Beam Search variants applied to classic AI optimization problems — with visualizations, performance benchmarking, and written analysis.

**Course:** Artificial Intelligence · **Student:** Nehal Aftab (24F-0518)  
**Language:** Python 3 · **Dependencies:** `matplotlib`, `random`, `math`

---

## 📋 Overview

This assignment implements and compares three families of local search algorithms across three distinct problem domains:

| Question | Algorithm Family | Problem |
|---|---|---|
| Q10 | Hill Climbing (3 variants) | 1D function maximization — f(x) = −(x−3)² + 9 |
| Q11 | Simulated Annealing | Travelling Salesman Problem (10 cities) |
| Q12 | Beam Search (2 variants) | 8-Queens Problem |

---

## 📁 File Structure

```
ai-search-algorithms/
│
├── q10_hill_climbing.py       # Simple, Steepest-Ascent, Random-Restart HC
├── q11_simulated_annealing.py # SA with geometric & linear cooling for TSP
├── q12_beam_search.py         # Local Beam Search & Stochastic Beam Search
└── README.md
```

---

## Q10 — Hill Climbing Variants

**Problem:** Maximize f(x) = −(x−3)² + 9 starting from x = 0, step size = 0.1

### Algorithms Implemented

**Simple Hill Climbing**
Takes the first improving neighbour found (either x+0.1 or x−0.1). Walks monotonically from x=0 to x=3 in 30 steps.

**Steepest-Ascent Hill Climbing**
Evaluates both neighbours at every step and picks the strictly better one. On this unimodal function, the path is identical to Simple HC.

**Random-Restart Hill Climbing**
Runs Steepest-Ascent 10 times from random starting points in [−10, 10]. Reports the best result found across all restarts.

### Results

| Algorithm | Best x | f(x) | Steps |
|---|---|---|---|
| Simple HC | 3.0 | 9.0 | 30 |
| Steepest-Ascent HC | 3.0 | 9.0 | 30 |
| Random-Restart HC | ≈ 3.0 | ≈ 9.0 | varies |

### Analysis

**Does Random Restart always help?**

- **Yes, on multimodal landscapes** — multiple restarts increase the probability of escaping local optima and finding the global maximum when several peaks exist.
- **No, on unimodal functions** — since f(x) = −(x−3)² + 9 has only one peak, every restart converges to the same answer regardless of starting point. The extra runs consume computation without any benefit.

### Output

The script plots all 10 random-restart trajectories overlaid on f(x), showing convergence from diverse starting points.

---

## Q11 — Simulated Annealing (TSP)

**Problem:** Find the shortest round-trip tour through 10 fixed cities.

```python
CITIES = [(0,0),(1,5),(3,2),(6,4),(8,1),(7,7),(4,9),(2,7),(5,5),(9,3)]
```

### Algorithm Details

| Parameter | Value |
|---|---|
| Initial temperature T₀ | 1000 |
| Geometric cooling factor α | 0.995 |
| Linear cooling step | −0.1/iteration |
| Iterations | 10,000 |
| Neighbour generation | Random swap of two cities |

**Acceptance rule:** A worse solution is accepted with probability P = e^(ΔE / T), where ΔE < 0. This allows the algorithm to escape local optima early in the search.

### Cooling Schedule Comparison

| Schedule | Update Rule | Behaviour | Typical Tour Distance |
|---|---|---|---|
| **Geometric** | T ← T × 0.995 | Slow decay; exploration maintained throughout | Lower (better) |
| **Linear** | T ← T − 0.1 | Reaches T ≈ 0 after ~10,000 steps; becomes greedy | Slightly higher |

**Key finding:** Geometric cooling consistently produces shorter tours because the gradual temperature decay allows late-stage exploration, helping the algorithm escape local minima that linear cooling gets trapped in once T approaches zero.

### Output

A dual-line plot showing best tour distance vs. iteration for both cooling schedules, making the convergence rate difference clearly visible.

---

## Q12 — Beam Search (8-Queens)

**Problem:** Place 8 queens on an 8×8 board so no two queens attack each other.

### State & Heuristic

- **State:** `state[i]` = row of the queen in column `i` (list of length 8)
- **Heuristic h:** Count of non-attacking queen pairs
- **Goal:** h = N(N−1)/2 = **28** (all 28 pairs are non-attacking)

### Algorithms Implemented

**Local Beam Search (k=5)**
Maintains k=5 candidate states. Each iteration generates all successors of all beams, sorts by heuristic, and keeps the strict top-5.

**Stochastic Beam Search (k=5)**
Same structure, but selects the next k states via weighted random sampling (probability proportional to h+1) instead of strict top-k selection.

### Results (20 runs each)

| Metric | Local Beam Search | Stochastic Beam Search |
|---|---|---|
| Success rate | ~30–60% | ~50–80% |
| Avg iterations to success | 3–8 | slightly more |
| Selection strategy | Strict top-k | Weighted probabilistic |
| Diversity | Low — collapses quickly | High — beams stay varied |

### Why Local Beam Search Fails

**Beam Convergence:** Because the algorithm always keeps the strict top-k states, all k beams quickly become identical or near-identical. Once diversity is lost, every beam generates the same successors and the search plateaus at a sub-optimal heuristic value with no way to escape.

**Why Stochastic fixes this:** Probabilistic selection preserves diversity across beams — lower-quality states occasionally get selected, keeping the search space varied. This acts similarly to mutation in genetic algorithms and is the primary reason for the higher success rate.

---

## 🛠️ Setup & Run

### Install Dependencies

```bash
pip install matplotlib
```

### Run Individual Questions

```bash
python q10_hill_climbing.py
python q11_simulated_annealing.py
python q12_beam_search.py
```

Each script prints results to the console and displays plots inline via `matplotlib`.

---

## 📊 Algorithm Comparison Summary

| Algorithm | Completeness | Handles Local Optima | Memory | Best For |
|---|---|---|---|---|
| Simple Hill Climbing | ✗ | ✗ | O(1) | Unimodal, smooth landscapes |
| Steepest-Ascent HC | ✗ | ✗ | O(b) | Small branching factor |
| Random-Restart HC | ✓ (prob.) | ✓ | O(1) | Multimodal with many peaks |
| Simulated Annealing | ✓ (prob.) | ✓ | O(1) | Combinatorial optimization |
| Local Beam Search | ✗ | ✗ | O(kb) | Fast, diversity not critical |
| Stochastic Beam Search | ✓ (prob.) | ✓ | O(kb) | Problems needing diversity |

---

## 📄 License

Academic assignment — FAST-NUCES. Not licensed for redistribution.
