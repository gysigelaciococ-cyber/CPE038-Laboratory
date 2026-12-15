from collections import deque

customers = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6']
actions = ['type A', 'type B', 'bold', 'type C', 'delete']
orders = ['coffee', 'tea', 'coffee', 'bread', 'coffee', 'tea']
log = ['U3', 'U1', 'U3', 'U2', 'U1', 'U4']

queue = deque(customers)
served = [queue.popleft() for _ in range(3)]
print("Served:", served)
print("Waiting:", list(queue))


stack = []
for a in actions:
    stack.append(a)

for _ in range(3):
    stack.pop()

print("Remaining actions:", stack)


counts = {}
for item in orders:
    counts[item] = counts.get(item, 0) + 1

for item, n in counts.items():
    print(item, n)


visitors = set(log)
print("Unique visitors:", len(visitors))
print("Who:", sorted(visitors))
