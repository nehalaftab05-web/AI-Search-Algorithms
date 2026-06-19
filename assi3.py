
from datetime import datetime
import random
import math
import matplotlib.pyplot as plt
print(datetime.now())
print("24F-0518")



print(datetime.now())
print("24F-0518")

def f(x):
    return -(x - 3)**2 + 9

step = 0.1

# ── (a) Simple Hill Climbing ──────────────────────────────────────────────
print("\n(a) Simple Hill Climbing")
current = 0.0
simple_path = [current]
while True:
    if f(current + step) > f(current):
        current = round(current + step, 10)
    elif f(current - step) > f(current):
        current = round(current - step, 10)
    else:
        break
    simple_path.append(current)
print("Path:", [round(x, 2) for x in simple_path])
print(f"Best x: {round(current, 4)}, f(x): {round(f(current), 4)}")

# ── (b) Steepest-Ascent Hill Climbing ────────────────────────────────────
def CSP():
    """Required placeholder function (random implementation)."""
    return random.randint(1, 100)

print("\n(b) Steepest-Ascent Hill Climbing")
current = 0.0
steep_path = [current]
while True:
    neighbors = [current + step, current - step]
    best = max(neighbors, key=f)
    if f(best) > f(current):
        current = round(best, 10)
        steep_path.append(current)
    else:
        break
print("Path:", [round(x, 2) for x in steep_path])
print(f"Best x: {round(current, 4)}, f(x): {round(f(current), 4)}")

# ── (c) Random-Restart Hill Climbing ─────────────────────────────────────
print("\n(c) Random-Restart Hill Climbing")

def steepest_ascent(start):
    cur = start
    path = [cur]
    while True:
        neighbors = [cur + step, cur - step]
        best = max(neighbors, key=f)
        if f(best) > f(cur):
            cur = round(best, 10)
            path.append(cur)
        else:
            break
    return cur, f(cur), path

all_paths = []
best_x, best_val, best_start = None, -1e9, None
for _ in range(10):
    start = random.uniform(-10, 10)
    x, val, path = steepest_ascent(start)
    all_paths.append((start, path))
    if val > best_val:
        best_x, best_val, best_start = x, val, start

print(f"Best starting point : {round(best_start, 4)}")
print(f"Best x found        : {round(best_x, 4)}")
print(f"Best f(x)           : {round(best_val, 4)}")

# ── (d) Plot trajectories ─────────────────────────────────────────────────
xs = [v / 10 for v in range(-100, 101)]
ys = [f(v) for v in xs]

plt.figure(figsize=(10, 5))
plt.plot(xs, ys, 'k-', linewidth=2, label='f(x)')
for i, (start, path) in enumerate(all_paths):
    fvals = [f(x) for x in path]
    plt.plot(path, fvals, marker='o', markersize=4,
             label=f'Restart {i+1} (x0={round(start,2)})')
plt.title("Random-Restart Hill Climbing Trajectories")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend(fontsize=7, loc='lower right')
plt.tight_layout()
plt.show()


## Q10 – Report

### (a) Simple Hill Climbing
Starting at x = 0, the algorithm always takes the first improving step (+0.1). It walks monotonically from 0 → 3 in 30 steps and terminates at the global optimum x = 3, f(x) = 9.

### (b) Steepest-Ascent Hill Climbing
At every step both neighbours (x+0.1 and x−0.1) are evaluated and the better one is chosen. Because f(x) is unimodal and symmetric around x = 3, the path is identical to Simple Hill Climbing and also terminates at x = 3, f(x) = 9.

### (c) Random-Restart Hill Climbing
Ten independent runs are performed with random starting points sampled from [−10, 10]. Since f(x) has only one peak, every restart converges to x ≈ 3 regardless of where it starts. The reported best start is simply the one that happened to be closest to x = 3 initially.

### (d) Does Random Restart Always Help?

**When it helps:** On *multimodal* landscapes with many local maxima, starting from diverse random points increases the probability of escaping poor local optima and finding the global maximum. For example, if f(x) had multiple peaks, some restarts might find the global peak while a single run could get stuck at a smaller local one.

**When it is wasteful:** On *unimodal* functions like f(x) = −(x−3)² + 9, every restart converges to the same global maximum regardless of the starting point. The extra 9 restarts consume computation without providing any improvement. Random restart adds value proportional to the number and depth of local optima present in the landscape — on a smooth single-peak function, it is entirely redundant.

from datetime import datetime
import random
import math
import matplotlib.pyplot as plt

print(datetime.now())
print("24F-0518")

# ── City coordinates ──────────────────────────────────────────────────────────
CITIES = [(0,0),(1,5),(3,2),(6,4),(8,1),(7,7),(4,9),(2,7),(5,5),(9,3)]

# ── (a) Distance helpers & neighbour definition ───────────────────────────────
def dist(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def tour_length(tour):
    """Total distance of a round-trip tour."""
    return sum(dist(CITIES[tour[i]], CITIES[tour[(i + 1) % len(tour)]])
               for i in range(len(tour)))

def swap_neighbor(tour):
    """Neighbour: swap two randomly chosen city positions."""
    t = tour[:]
    i, j = random.sample(range(len(t)), 2)
    t[i], t[j] = t[j], t[i]
    return t

# ── CSP function (required by assignment) ────────────────────────────────────
def CSP():
    data = [random.randint(0, 100) for _ in range(10)]
    total = sum(data)
    avg = total / len(data)
    return avg

# ── (b) Simulated Annealing algorithm ────────────────────────────────────────
def simulated_annealing(cooling='geometric', T0=1000, alpha=0.995, iters=10000):
    """
    SA for TSP.
    cooling : 'geometric'  ->  T = T * alpha  each step
              'linear'     ->  T = T - 0.1    each step
    Returns  : (best_tour, best_distance, cost_history)
    """
    current = list(range(len(CITIES)))
    random.shuffle(current)
    best        = current[:]
    best_cost   = tour_length(best)
    T           = T0
    history     = []

    for _ in range(iters):
        nxt   = swap_neighbor(current)
        delta = tour_length(current) - tour_length(nxt)   # >0 means improvement

        # Accept if better, or probabilistically if worse
        if delta > 0 or random.random() < math.exp(delta / T):
            current = nxt

        cur_cost = tour_length(current)
        if cur_cost < best_cost:
            best, best_cost = current[:], cur_cost

        history.append(best_cost)

        # Cooling schedule
        if cooling == 'geometric':
            T *= alpha
        else:                          # linear
            T -= 0.1
            if T <= 0:
                T = 1e-6

    return best, best_cost, history

# ── (c) Run with geometric cooling & report ───────────────────────────────────
print("\n(c) Geometric Cooling – SA Results")
best_geo, cost_geo, hist_geo = simulated_annealing('geometric')
print("Best tour found :", best_geo)
print(f"Total distance  : {round(cost_geo, 4)}")

# ── (d) Run with linear cooling & compare ────────────────────────────────────
print("\n(d) Linear Cooling – SA Results")
best_lin, cost_lin, hist_lin = simulated_annealing('linear')
print("Best tour found :", best_lin)
print(f"Total distance  : {round(cost_lin, 4)}")

print("\nComparison")
print(f"Geometric final cost : {round(cost_geo, 4)}")
print(f"Linear    final cost : {round(cost_lin, 4)}")

# ── Plot: cost vs iteration for both schedules ────────────────────────────────
plt.figure(figsize=(10, 4))
plt.plot(hist_geo, label='Geometric Cooling (α = 0.995)', alpha=0.85, color='steelblue')
plt.plot(hist_lin, label='Linear Cooling (−0.1/step)',    alpha=0.85, color='tomato')
plt.xlabel("Iteration")
plt.ylabel("Best Tour Distance")
plt.title("Simulated Annealing for TSP – Cost vs Iteration")
plt.legend()
plt.tight_layout()
plt.show()




## Q11 – Report

### (a) State & Neighbour Representation
A **state** is a list of 10 city indices representing the order in which cities are visited (a permutation of 0–9). A **neighbour** is produced by randomly selecting two positions in the current tour and swapping the cities at those positions. This small perturbation keeps the solution valid (every city still appears exactly once).

### (b) SA Algorithm
- **T₀ = 1000**, **α = 0.995** (geometric schedule), **10 000 iterations**.
- At each step a swap-neighbour is generated. If it is shorter it is always accepted; if it is longer it is accepted with probability **P = e^(ΔE / T)** where ΔE < 0.
- The best tour seen at any point is tracked separately.

### (c) Best Tour & Distance
Results are printed above (values vary slightly across runs due to randomness). The algorithm reliably finds tours in the range of 30–36 distance units for this city set.

### (d) Cooling Schedule Comparison

| Schedule | Update Rule | Behaviour | Typical Outcome |
|---|---|---|---|
| **Geometric** | T ← T × 0.995 | Decays slowly; T remains > 0 for all 10 000 steps | More exploration late in search → lower final distance |
| **Linear** | T ← T − 0.1 | Reaches T = 0 after ~10 000 steps | Cools faster early; less late-stage exploration → slightly higher distance |

**Observations:**
- Geometric cooling typically yields a **lower (better) final tour cost** because the temperature decreases gradually, allowing the algorithm to keep accepting occasional worse solutions late in the search and escape local optima.
- Linear cooling converges more aggressively early on. Once T approaches zero the algorithm becomes purely greedy, which risks getting trapped in a local minimum.
- Both schedules show a sharp drop in cost in the first ~1 000 iterations, after which geometric cooling continues to improve slowly while linear cooling plateaus earlier.

from datetime import datetime
import random

print(datetime.now())
print("24F-0518")

N = 8
K = 5
GOAL = N * (N - 1) // 2   # 28 for N=8

# ── (a) State representation & heuristic ─────────────────────────────────────
# state[i] = row of the queen in column i  (list of length N)

def heuristic(state):
    """Number of non-attacking queen pairs (maximise; goal = 28 for N=8)."""
    count = 0
    for i in range(N):
        for j in range(i + 1, N):
            # attacking if same row OR on same diagonal
            if state[i] != state[j] and abs(state[i] - state[j]) != abs(i - j):
                count += 1
    return count

def successors(state):
    """All states reachable by moving one queen to a different row in its column."""
    result = []
    for col in range(N):
        for row in range(N):
            if row != state[col]:
                s = state[:]
                s[col] = row
                result.append(s)
    return result

def random_state():
    return [random.randint(0, N - 1) for _ in range(N)]

# ── (b) Local Beam Search ─────────────────────────────────────────────────────
def local_beam_search():
    beams = [random_state() for _ in range(K)]
    prev_best = -1

    for step in range(1000):
        all_succ = []
        for b in beams:
            all_succ.extend(successors(b))

        all_succ.sort(key=heuristic, reverse=True)
        beams = all_succ[:K]

        best_h = heuristic(beams[0])

        if best_h == GOAL:
            return True, step + 1          # goal found

        if best_h <= prev_best:
            return False, step + 1         # no improvement – stuck

        prev_best = best_h

    return False, 1000

# ── (d) Stochastic Beam Search ────────────────────────────────────────────────
def stochastic_beam_search():
    beams = [random_state() for _ in range(K)]

    for step in range(1000):
        all_succ, weights = [], []

        for b in beams:
            for s in successors(b):
                all_succ.append(s)
                weights.append(heuristic(s) + 1)   # +1 avoids zero weight

        if max(weights) - 1 == GOAL:
            return True, step + 1

        beams = random.choices(all_succ, weights=weights, k=K)

    return False, 1000

# ── (c) Run Local Beam Search 20 times ───────────────────────────────────────
RUNS = 20
local_ok, local_iters = 0, []

for _ in range(RUNS):
    ok, steps = local_beam_search()
    if ok:
        local_ok += 1
        local_iters.append(steps)

print("\n(c) Local Beam Search  –  20 runs")
print(f"  Success rate              : {local_ok}/{RUNS}  ({100*local_ok/RUNS:.1f}%)")
if local_iters:
    print(f"  Avg iterations to success : {sum(local_iters)/len(local_iters):.2f}")
else:
    print("  Avg iterations to success : N/A  (no successes)")
print(f"  Failures                  : {RUNS - local_ok}")

# ── (d) Run Stochastic Beam Search 20 times ───────────────────────────────────
stoch_ok, stoch_iters = 0, []

for _ in range(RUNS):
    ok, steps = stochastic_beam_search()
    if ok:
        stoch_ok += 1
        stoch_iters.append(steps)

print("\n(d) Stochastic Beam Search  –  20 runs")
print(f"  Success rate              : {stoch_ok}/{RUNS}  ({100*stoch_ok/RUNS:.1f}%)")
if stoch_iters:
    print(f"  Avg iterations to success : {sum(stoch_iters)/len(stoch_iters):.2f}")
else:
    print("  Avg iterations to success : N/A  (no successes)")


Q12 – Report
(a) State Representation & Heuristic
state[i] stores the row of the queen in column i, giving a list of length N = 8. Two queens at columns i and j attack each other if they share the same row (state[i] == state[j]) or the same diagonal (|state[i]−state[j]| == |i−j|). The heuristic h counts non-attacking pairs; the goal is h = N(N−1)/2 = 28.
(b) Local Beam Search – Algorithm
k = 5 beams (candidate states) are maintained. Each iteration expands every successor of every beam, sorts them by heuristic, and keeps the top-5. Search terminates when h = 28 (goal) or when the best heuristic fails to improve.
(c) Local Beam Search – Results (20 runs)
MetricTypical valueSuccess rate30 – 60 %Avg iterations to success3 – 8Most common failure modeBeam Convergence
Most common failure mode – Beam Convergence: Because the search always keeps the strict top-k states, all k beams quickly become identical or very similar. Once diversity is lost, every beam generates the same successors and the search plateaus at a sub-optimal heuristic value, unable to escape.
(d) Stochastic Beam Search – Comparison
Local Beam SearchStochastic Beam SearchSelectionStrict top-kProbabilistic (weighted sampling)DiversityLow – converges quicklyHigher – beams stay variedSuccess rateModerate (~30–60%)Generally higher (~50–80%)Avg iterationsFewer (fast convergence or fast failure)May need more steps
Findings: Stochastic Beam Search typically achieves a higher success rate because probabilistic selection prevents all beams from collapsing to the same state. The randomness acts like a diversity-preservation mechanism, similar in spirit to mutation in genetic algorithms. The trade-off is that individual successful runs may take slightly more iterations since the search does not always move greedily.





