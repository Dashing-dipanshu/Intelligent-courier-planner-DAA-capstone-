from dataclasses import dataclass
import random
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    destination: str
    weight: int
    value: int
    deadline: int  # Hours until delivery is due (lower = more urgent)


def get_sample_dataset() -> Tuple[List[Parcel], Dict[str, List[Tuple[str, float]]], int]:
    """Returns a small, verifiable dataset (parcels, city graph, vehicle capacity)."""
    parcels = [
        Parcel("P1", "A", weight=4, value=40, deadline=2),
        Parcel("P2", "B", weight=3, value=30, deadline=1),
        Parcel("P3", "E", weight=5, value=50, deadline=3),
        Parcel("P4", "D", weight=2, value=25, deadline=2),
        Parcel("P5", "C", weight=6, value=45, deadline=4),
        Parcel("P6", "C", weight=3, value=35, deadline=1),
    ]

    # Weighted undirected road network (distance in km)
    edges = [
        ("Depot", "A", 4),
        ("Depot", "B", 2),
        ("A", "B", 1),
        ("A", "C", 5),
        ("B", "C", 8),
        ("B", "D", 10),
        ("C", "D", 2),
        ("C", "E", 6),
        ("D", "E", 3),
        ("A", "E", 12),
    ]

    graph: Dict[str, List[Tuple[str, float]]] = {}
    for u, v, dist in edges:
        graph.setdefault(u, []).append((v, float(dist)))
        graph.setdefault(v, []).append((u, float(dist)))

    vehicle_capacity = 10
    return parcels, graph, vehicle_capacity


def generate_random_dataset(
    num_parcels: int,
    num_nodes: int,
    vehicle_capacity: int,
    seed: int = 42,
) -> Tuple[List[Parcel], Dict[str, List[Tuple[str, float]]], int]:
    """Generates a connected random city graph and parcel list for scalability testing."""
    rng = random.Random(seed)
    nodes = ["Depot"] + [f"N{i}" for i in range(1, num_nodes)]
    graph: Dict[str, List[Tuple[str, float]]] = {n: [] for n in nodes}

    # Guarantee connectivity via a random spanning tree
    for i in range(1, num_nodes):
        parent = nodes[rng.randint(0, i - 1)]
        dist = float(rng.randint(1, 20))
        graph[parent].append((nodes[i], dist))
        graph[nodes[i]].append((parent, dist))

    # Add extra cross-edges to simulate realistic road density (~3 edges/node)
    extra_edges = num_nodes * 2
    for _ in range(extra_edges):
        u, v = rng.sample(nodes, 2)
        dist = float(rng.randint(2, 25))
        if all(neighbor != v for neighbor, _ in graph[u]):
            graph[u].append((v, dist))
            graph[v].append((u, dist))

    delivery_nodes = nodes[1:]
    max_item_weight = max(2, min(15, vehicle_capacity // 3))
    parcels = [
        Parcel(
            parcel_id=f"P{i + 1}",
            destination=rng.choice(delivery_nodes),
            weight=rng.randint(1, max_item_weight),
            value=rng.randint(10, 100),
            deadline=rng.randint(1, 12),
        )
        for i in range(num_parcels)
    ]

    return parcels, graph, vehicle_capacity