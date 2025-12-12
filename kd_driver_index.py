# kd_driver_index.py
from scipy.spatial import KDTree
import numpy as np

class KDDriverIndex:
    def __init__(self, drivers):
        self.drivers = list(drivers)
        pts = np.array([[d.x, d.y] for d in self.drivers])
        self.tree = KDTree(pts) if len(pts) else None

    def query(self, x, y, k=5):
        if not self.tree:
            return []
        dist, idx = self.tree.query([x, y], k=min(k, len(self.drivers)))
        if hasattr(idx, "__len__"):
            return [self.drivers[i] for i in idx]
        return [self.drivers[idx]]
