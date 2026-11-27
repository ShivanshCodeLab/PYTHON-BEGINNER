from collections import deque
import heapq

q = deque([10, 20, 30])
q.append(40)
print("Queue popleft:", q.popleft())

h = [5, 1, 9, 3]
heapq.heapify(h)
heapq.heappush(h, 0)
print("Smallest from heap:", heapq.heappop(h))
