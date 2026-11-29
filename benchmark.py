import os
import time
from models import generate_random_dataset
from algorithms import merge_sort_parcels, knapsack_packing, dijkstra, plan_delivery_route

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def run_benchmark():
    test_cases = [
        ("Small",  15,   10,  25),
        ("Medium", 100,  40,  100),
        ("Large",  300,  100, 250),
        ("Stress", 600,  200, 400),
    ]

    results = []

    print(f"{'Case':<8}{'N':<6}{'V':<6}{'W':<6}{'Sort(ms)':<12}{'DP(ms)':<12}{'Route(ms)':<12}{'Total(ms)':<12}")
    print("-" * 74)

    for label, n_parcels, n_nodes, cap in test_cases:
        parcels, graph, capacity = generate_random_dataset(n_parcels, n_nodes, cap)

        t0 = time.perf_counter()
        sorted_p = merge_sort_parcels(parcels)
        t1 = time.perf_counter()

        selected, _, _, _ = knapsack_packing(sorted_p, capacity)
        t2 = time.perf_counter()

        stops = [p.destination for p in selected]
        plan_delivery_route(graph, "Depot", stops)
        t3 = time.perf_counter()

        sort_ms = (t1 - t0) * 1000
        dp_ms = (t2 - t1) * 1000
        route_ms = (t3 - t2) * 1000
        total_ms = (t3 - t0) * 1000

        results.append((label, sort_ms, dp_ms, route_ms, total_ms))
        print(
            f"{label:<8}{n_parcels:<6}{n_nodes:<6}{cap:<6}"
            f"{sort_ms:<12.3f}{dp_ms:<12.3f}{route_ms:<12.3f}{total_ms:<12.3f}"
        )

    if HAS_MATPLOTLIB:
        os.makedirs("outputs", exist_ok=True)
        labels = [r[0] for r in results]
        sort_times = [r[1] for r in results]
        dp_times = [r[2] for r in results]
        route_times = [r[3] for r in results]

        x = range(len(labels))
        width = 0.25

        plt.figure(figsize=(9, 5))
        plt.bar([i - width for i in x], sort_times, width, label="Merge Sort O(N log N)")
        plt.bar(x, dp_times, width, label="0/1 Knapsack DP O(N·W)")
        plt.bar([i + width for i in x], route_times, width, label="Dijkstra + NN-TSP")

        plt.xticks(list(x), labels)
        plt.ylabel("Execution Time (ms)")
        plt.title("Courier Planner Runtime Performance Across Dataset Scales")
        plt.legend()
        plt.grid(axis="y", linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.savefig("outputs/runtime_chart.png", dpi=150)
        print("\nSaved runtime chart to outputs/runtime_chart.png")
    else:
        print("\nInstall matplotlib (`pip install matplotlib`) to generate runtime_chart.png.")


if __name__ == "__main__":
    run_benchmark()