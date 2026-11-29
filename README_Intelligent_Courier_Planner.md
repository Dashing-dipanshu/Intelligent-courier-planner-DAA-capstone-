# Intelligent Courier Planning System (DAA Capstone)

A Python prototype that combines sorting, dynamic programming, shortest-path graph algorithms, and a TSP approximation to plan parcel selection and delivery routes.

## Features

- **Parcel prioritization — Merge Sort:** sorts parcels by earliest deadline first; parcels with the same deadline are ordered by higher priority value first.
- **Packing optimization — 0/1 Knapsack DP:** selects a subset of parcels that maximizes total priority value without exceeding the vehicle's weight capacity.
- **Shortest paths — Dijkstra:** computes shortest distances from the depot and each selected delivery stop to all other active stops.
- **Route planning — Nearest-Neighbor TSP heuristic:** chooses the nearest unvisited delivery stop, then returns to the depot. Dijkstra paths are used to expand the stop order into a road-level path.
- **Performance benchmark:** measures sorting, DP, and route-planning execution times on four generated dataset sizes and saves a runtime chart.

## Project structure

```text
Intelligent-courier-planner-DAA-capstone/
├── algorithms.py              # Merge Sort, Knapsack DP, Dijkstra, NN-TSP
├── benchmark.py                # Runtime tests and chart generation
├── main.py                     # Main demonstration program
├── models.py                   # Parcel model and sample/random datasets
├── README.md                   # Project documentation
└── outputs/
    ├── runtime_chart.png       # Benchmark runtime chart
    └── sample_run.txt          # Captured sample application output
```

## Requirements

- Python 3.10 or newer
- `matplotlib` (optional; required only to generate the runtime chart)

Install the optional plotting dependency:

```bash
python -m pip install matplotlib
```

No third-party package is required to run the main application; it uses the Python standard library.

## Run the application

Open a terminal in the project directory and run:

```bash
python main.py
```

The program prints:
1. Parcels sorted by deadline and value.
2. The 0/1 Knapsack DP table.
3. The selected parcel IDs, total weight, total priority value, and capacity utilization.
4. The weighted road graph.
5. The pairwise shortest-path distance matrix.
6. The approximate delivery stop order, expanded road path, and total route distance.

## Run the performance benchmark

```bash
python benchmark.py
```

The benchmark uses deterministic generated datasets with these sizes:

| Case | Parcels (N) | Graph nodes (V) | Capacity (W) |
|---|---:|---:|---:|
| Small | 15 | 10 | 25 |
| Medium | 100 | 40 | 100 |
| Large | 300 | 100 | 250 |
| Stress | 600 | 200 | 400 |

It prints measured times for Merge Sort, Knapsack DP, route planning, and total execution. If Matplotlib is installed, it writes `outputs/runtime_chart.png`.

## Sample result

For the built-in sample dataset, the application selects parcels **P6, P4, and P3**:

- Total packed weight: **10 kg / 10 kg**
- Total priority value: **110**
- Capacity utilization: **100%**
- Approximate stop sequence: **Depot → C → D → E → Depot**
- Total route distance: **26 km**

The expanded road path is:

```text
Depot → B → A → C → D → E → D → C → A → B → Depot
```

Your actual terminal output is also saved in `outputs/sample_run.txt`.

## Algorithm design and complexity

| Component | Technique | Time complexity | Space complexity |
|---|---|---|---|
| Parcel ordering | Merge Sort | O(N log N) | O(N) |
| Packing | 0/1 Knapsack DP | O(N × W) | O(N × W) |
| One-source shortest paths | Dijkstra with binary min-heap | O((V + E) log V) | O(V + E) |
| Delivery stop ordering | Nearest-Neighbor heuristic | O(K²) after distances are available | O(K²) for the distance matrix |
| Route distance preparation | Dijkstra from depot and each stop | O(K × (V + E) log V) | O(K × V) for stored distance/predecessor data |

Where:
- `N` = number of parcels
- `W` = vehicle capacity in integer weight units
- `V` = number of graph vertices
- `E` = number of graph edges
- `K` = number of unique selected delivery stops plus the depot

The route planner runs Dijkstra from each active stop to build pairwise shortest-path distances. The nearest-neighbor heuristic then orders the stops. Its route is an approximation and is **not guaranteed to be globally optimal**.

## Benchmark results

One measured run in the supplied environment produced:

| Case | Merge Sort (ms) | Knapsack DP (ms) | Route planning (ms) | Total (ms) |
|---|---:|---:|---:|---:|
| Small | 0.044 | 0.046 | 0.088 | 0.178 |
| Medium | 0.145 | 1.027 | 0.928 | 2.100 |
| Large | 0.520 | 7.732 | 5.851 | 14.104 |
| Stress | 1.122 | 27.149 | 22.930 | 51.201 |

These are observed timings from one execution, not fixed performance guarantees. Results vary by computer, Python version, system load, and dataset.

## Assumptions and limitations

- Road distances are non-negative and the sample/random graph is undirected and connected.
- Parcel weights and vehicle capacity are integer values because the DP table is indexed by capacity.
- The DP objective maximizes the sum of parcel `value` fields. Deadlines determine sorting order, but are not an additional constraint or penalty in the knapsack objective.
- Multiple parcels for the same destination are treated as one route stop.
- The nearest-neighbor TSP method is a heuristic; a shorter tour may exist.
- The prototype does not model traffic, service time at customers, vehicle time windows, multiple vehicles, or live map data.

## Possible future improvements

- Add deadline feasibility and delivery-time constraints to parcel selection.
- Use 1D Knapsack DP to reduce memory from O(N × W) to O(W).
- Add 2-opt local search after nearest-neighbor route construction.
- Support directed roads, disconnected graphs, and robust unreachable-node handling.
- Add CSV/JSON input, route visualization, and a user interface.
- Repeat benchmarks and report averages to reduce timing noise.

## Files

- `main.py` — run the sample courier-planning workflow.
- `benchmark.py` — run performance tests.
- `algorithms.py` — algorithm implementations.
- `models.py` — data structures and dataset generators.
- `outputs/runtime_chart.png` — generated runtime comparison chart.
- `outputs/sample_run.txt` — sample console output.

---
**Project:** Intelligent Courier Planning System  
**Course area:** Design and Analysis of Algorithms (DAA)
