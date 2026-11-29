from models import get_sample_dataset
from algorithms import merge_sort_parcels, knapsack_packing, plan_delivery_route


def print_dp_table(dp, parcels, capacity):
    print("\n--- 0/1 Knapsack DP Table (Rows: Parcels, Cols: Capacity 0..W) ---")
    header = "Item\\Cap | " + " ".join(f"{w:>3}" for w in range(capacity + 1))
    print(header)
    print("-" * len(header))
    for i, row in enumerate(dp):
        label = "None" if i == 0 else parcels[i - 1].parcel_id
        values = " ".join(f"{val:>3}" for val in row)
        print(f"{label:<8} | {values}")


def main():
    parcels, graph, capacity = get_sample_dataset()
    depot = "Depot"

    print("=" * 65)
    print("        INTELLIGENT COURIER PLANNING SYSTEM (PROTOTYPE)")
    print("=" * 65)

    # --- PHASE 2A: SORTING ---
    sorted_parcels = merge_sort_parcels(parcels)
    print("\n[PHASE 2A] Prioritized Parcels (Merge Sort: Deadline ASC, Value DESC)")
    print(f"{'ID':<6}{'Dest':<8}{'Weight(kg)':<12}{'Value':<8}{'Deadline(h)':<12}")
    print("-" * 46)
    for p in sorted_parcels:
        print(f"{p.parcel_id:<6}{p.destination:<8}{p.weight:<12}{p.value:<8}{p.deadline:<12}")

    # --- PHASE 2B: 0/1 KNAPSACK DP ---
    selected, total_val, total_wt, dp_table = knapsack_packing(sorted_parcels, capacity)
    print_dp_table(dp_table, sorted_parcels, capacity)

    utilization = (total_wt / capacity) * 100
    print(f"\n[PHASE 2B] Optimized Packing Plan (Vehicle Capacity: {capacity} kg)")
    print(f"Selected Parcels : {[p.parcel_id for p in selected]}")
    print(f"Total Weight Used: {total_wt}/{capacity} kg ({utilization:.1f}% utilization)")
    print(f"Total Priority   : {total_val}")

    # --- PHASE 3: GRAPH & ROUTE PLANNING ---
    print("\n[PHASE 3A] City Road Network (Adjacency List)")
    for node, neighbors in graph.items():
        edge_str = ", ".join(f"{nbr}({d:.0f}km)" for nbr, d in neighbors)
        print(f"  {node:<6} -> {edge_str}")

    stops = [p.destination for p in selected]
    stop_order, expanded_path, total_dist, dist_matrix = plan_delivery_route(
        graph, depot, stops
    )

    print("\n[PHASE 3B] Pairwise Shortest-Path Matrix (Dijkstra)")
    nodes = list(dist_matrix.keys())
    print("From\\To  | " + " ".join(f"{n:>6}" for n in nodes))
    print("-" * (11 + 7 * len(nodes)))
    for u in nodes:
        row_str = " ".join(f"{dist_matrix[u][v]:>6.1f}" for v in nodes)
        print(f"{u:<8} | {row_str}")

    print("\n[PHASE 3C] Final Delivery Route (Nearest-Neighbor TSP)")
    print(f"Stop Sequence    : {' -> '.join(stop_order)}")
    print(f"Full Road Path   : {' -> '.join(expanded_path)}")
    print(f"Total Distance   : {total_dist:.1f} km")
    print("=" * 65)


if __name__ == "__main__":
    main()