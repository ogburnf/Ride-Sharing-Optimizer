# driver_heap.py
import heapq

class DriverHeap:
    def __init__(self):
        self.heap = []

    def push(self, eta, driver):
        heapq.heappush(self.heap, (eta, driver.id, driver))

    def pop(self):
        if not self.heap:
            return None
        eta, _, driver = heapq.heappop(self.heap)
        return eta, driver
