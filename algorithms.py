import heapq
from typing import Dict, List, Tuple
from models import Parcel


# ==========================================
# PHASE 2A: MERGE SORT (PRIORITIZATION)
# ==========================================
def merge_sort_parcels(parcels: List[Parcel]) -> List[Parcel]:
    """
    Sorts parcels by (deadline ASC, value DESC) using stable Merge Sort.
    Time Complexity: O(N log N) | Space Complexity: O(N)
    """
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    return _merge(left, right)


def _merge(left: List[Parcel], right: List[Parcel]) -> List[Parcel]:
    merged: List[Parcel] = []
    i = j = 0

    while i < len(left) and j < len(right):
        left_key = (left[i].deadline, -left[i].value)
        right_key = (right[j].deadline, -right[j].value)
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# ==========================================
# PHASE 2B: 0/1 KNAPSACK (DYNAMIC PROGRAMMING)
# ==========================================
def knapsack_packing(
    parcels: List[Parcel], capacity: int
) -> Tuple[List[Parcel], int, int, List[List[int]]]:
    """
    Determines the optimal subset of parcels to maximize total priority value
    within vehicle weight capacity using bottom-up 0/1 Knapsack DP.
    Time Complexity: O(N * W) | Space Complexity: O(N * W)
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = parcels[i - 1].weight
        val = parcels[i - 1].value
        for w in range(capacity + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - wt] + val)
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack through DP table to recover selected parcels
    selected: List[Parcel] = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= parcels[i - 1].weight

    selected.reverse()
    total_value = dp[n][capacity]
    total_weight = sum(p.weight for p in selected)
    return selected, total_value, total_weight, dp


# ==========================================
# PHASE 3A: DIJKSTRA'S SHORTEST PATH
# ==========================================
def dijkstra(
    graph: Dict[str, List[Tuple[str, float]]], start: str
) -> Tuple[Dict[str, float], Dict[str, str | None]]:
    """
    Computes shortest distances and predecessor map from 'start' to all nodes.
    Time Complexity: O((V + E) log V) using binary min-heap.
    """
    distances: Dict[str, float] = {node: float("inf") for node in graph}
    predecessors: Dict[str, str | None] = {node: None for node in graph}
    distances[start] = 0.0

    pq: List[Tuple[float, str]] = [(0.0, start)]

    while pq:
        curr_dist, u = heapq.heappop(pq)
        if curr_dist > distances[u]:
            continue

        for v, weight in graph[u]:
            new_dist = curr_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                predecessors[v] = u
                heapq.heappush(pq, (new_dist, v))

    return distances, predecessors


def reconstruct_path(predecessors: Dict[str, str | None], target: str) -> List[str]:
    """Reconstructs the node-by-node shortest path to 'target'."""
    path: List[str] = []
    curr: str | None = target
    while curr is not None:
        path.append(curr)
        curr = predecessors[curr]
    path.reverse()
    return path


# ==========================================
# PHASE 3B: NEAREST-NEIGHBOR TSP APPROXIMATION
# ==========================================
def plan_delivery_route(
    graph: Dict[str, List[Tuple[str, float]]],
    depot: str,
    stops: List[str],
) -> Tuple[List[str], List[str], float, Dict[str, Dict[str, float]]]:
    """
    1. Runs Dijkstra from the depot and each unique delivery stop.
    2. Applies Nearest-Neighbor TSP heuristic to order the stops.
    3. Expands the tour into the full street-level node sequence.
    """
    unique_stops = sorted(set(stops) - {depot})
    active_nodes = [depot] + unique_stops

    dist_matrix: Dict[str, Dict[str, float]] = {}
    pred_map: Dict[str, Dict[str, str | None]] = {}

    for node in active_nodes:
        dists, preds = dijkstra(graph, node)
        dist_matrix[node] = {target: dists[target] for target in active_nodes}
        pred_map[node] = preds

    # Nearest-Neighbor heuristic starting at depot
    unvisited = set(unique_stops)
    stop_order = [depot]
    current = depot
    total_distance = 0.0

    while unvisited:
        nearest = min(unvisited, key=lambda nxt: dist_matrix[current][nxt])
        total_distance += dist_matrix[current][nearest]
        stop_order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Return to depot
    total_distance += dist_matrix[current][depot]
    stop_order.append(depot)

    # Expand stop sequence into full road path
    expanded_path: List[str] = [depot]
    for i in range(len(stop_order) - 1):
        u, v = stop_order[i], stop_order[i + 1]
        segment = reconstruct_path(pred_map[u], v)
        expanded_path.extend(segment[1:])

    return stop_order, expanded_path, total_distance, dist_matrix