# dispatcher.py
import networkx as nx
from kd_driver_index import KDDriverIndex

def compute_travel_time(graph, source_node, target_node):
    try:
        return nx.shortest_path_length(graph, source=source_node, target=target_node, weight='weight')
    except nx.NetworkXNoPath:
        return float('inf')

def naive_dispatch(graph, drivers, rider):
    best = None
    best_eta = float('inf')
    for d in drivers:
        if d.available:
            eta = compute_travel_time(graph, d.node, rider.node)
            if eta < best_eta:
                best_eta = eta
                best = d
    if best:
        best.available = False
    return best, best_eta

def optimized_dispatch(graph, kd_index, drivers, rider, k_candidates=4):
    candidates = kd_index.query(rider.x, rider.y, k=k_candidates)
    best = None
    best_eta = float('inf')
    for d in candidates:
        if d.available:
            eta = compute_travel_time(graph, d.node, rider.node)
            if eta < best_eta:
                best_eta = eta
                best = d
    if best:
        best.available = False
    return best, best_eta
