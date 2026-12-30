import heapq

queue = []

heapq.heappush(queue, (3, "Low Priority"))
heapq.heappush(queue, (1, "High Priority"))
heapq.heappush(queue, (2, "Medium Priority"))

while queue:
    priority, task = heapq.heappop(queue)
    print(priority, task)