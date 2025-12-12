# city_graph.py
import networkx as nx

def build_grid_graph(rows=3, cols=3, spacing=1.0):
    G = nx.Graph()
    positions = {}

    for r in range(rows):
        for c in range(cols):
            node = f"{r}-{c}"
            x, y = c * spacing, r * spacing
            G.add_node(node, pos=(x, y))
            positions[node] = (x, y)

    for r in range(rows):
        for c in range(cols):
            node = f"{r}-{c}"
            for dr, dc in [(1,0), (0,1), (-1,0), (0,-1)]:
                rr, cc = r + dr, c + dc
                if 0 <= rr < rows and 0 <= cc < cols:
                    neigh = f"{rr}-{cc}"
                    if not G.has_edge(node, neigh):
                        x1, y1 = positions[node]
                        x2, y2 = positions[neigh]
                        dist = ((x1-x2)**2 + (y1-y2)**2)**0.5
                        G.add_edge(node, neigh, weight=dist)

    return G
