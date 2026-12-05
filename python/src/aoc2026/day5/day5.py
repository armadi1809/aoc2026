from itertools import product
from collections import deque

def updated_value(current, next): 
    next = next[1:len(next) - 1]
    if next.isdigit():
        if current == "0":
            return next
        else:
            return current + next
    if next[0] == "*":
        return str(int(current) * int(next[1:]))
    if next[0] == "/":
        if current == 0:
            return current
        else:
            return str(int(current) // int(next[1:]))
    if "->" in next:
        [a, b] = next.split("->")
        return current.replace(a, b)
    if next == "oct":
        return str(oct(int(current)))[2:]
    if next == "bksp":
        if len(current) == 1:
            return "0"
        return current[:-1]

file = open("input.txt")
inputs = file.readline().split(" ")

perms = list(product(inputs, repeat=3)) + list(product(inputs, repeat=2)) + list(product(inputs, repeat=1))
res = {0}
for perm in perms:
    current = "0"
    for next in perm:
        current = updated_value(current, next)
    res.add(int(current))
print("Part 1: ", sum(list(res)))

visited = {0}
queue = deque(["0"])

while queue: 
    current = queue.popleft()
    for btn in inputs:
        nxt = updated_value(current, btn)
        if int(nxt) <= 9999 and nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)
reachable_nums = {int(x) for x in visited}
print("Part 2: ", sum(reachable_nums))