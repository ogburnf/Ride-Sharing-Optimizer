# Main.py
import random
import networkx as nx
from models import Driver, Rider
from city_graph import build_grid_graph
from kd_driver_index import KDDriverIndex
from dispatcher import naive_dispatch, optimized_dispatch

def create_drivers(G, n=8):
    positions = nx.get_node_attributes(G, 'pos')
    nodes = list(positions.keys())
    drivers = []

    for _ in range(n):
        node = random.choice(nodes)
        x, y = positions[node]
        dx = x + random.uniform(-0.3, 0.3)
        dy = y + random.uniform(-0.3, 0.3)
        drivers.append(Driver(dx, dy, node))

    return drivers

def create_riders(G, n=12):
    positions = nx.get_node_attributes(G, 'pos')
    nodes = list(positions.keys())
    riders = []

    for _ in range(n):
        node = random.choice(nodes)
        x, y = positions[node]
        dx = x + random.uniform(-0.3, 0.3)
        dy = y + random.uniform(-0.3, 0.3)
        riders.append(Rider(dx, dy, node))

    return riders

def simulate(G, drivers, riders, optimized=True):
    for d in drivers:
        d.available = True

    kd_index = KDDriverIndex(drivers) if optimized else None

    total_eta = 0
    matched = 0

    for r in riders:
        if optimized:
            d, eta = optimized_dispatch(G, kd_index, drivers, r)
        else:
            d, eta = naive_dispatch(G, drivers, r)

        if d:
            total_eta += eta
            matched += 1

    avg = total_eta / matched if matched > 0 else float('inf')

    return avg, matched

def main():
    random.seed(3)
    G = build_grid_graph(3, 3)
    drivers = create_drivers(G, 8)
    riders = create_riders(G, 12)

    print("\n===== NAIVE DISPATCH =====")
    avg1, count1 = simulate(G, drivers, riders, optimized=False)
    print(f"Matched: {count1} | Avg Wait: {avg1:.3f}")

    print("\n===== OPTIMIZED DISPATCH =====")
    avg2, count2 = simulate(G, drivers, riders, optimized=True)
    print(f"Matched: {count2} | Avg Wait: {avg2:.3f}")

    print("\n===== SUMMARY =====")
    print(f"Naive Avg Wait:     {avg1:.3f}")
    print(f"Optimized Avg Wait: {avg2:.3f}")

if __name__ == "__main__":
    main()