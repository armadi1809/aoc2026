from typing import Counter

file = open("input.txt")
nums = [int(line.strip()) for line in file.readlines()]

numsCounter = Counter(nums)

numsSorted = sorted(numsCounter.items(), key=lambda x: x[1], reverse=True)

print("Part 1: ", numsSorted[0][0] * numsSorted[1][0] * numsSorted[2][0])
n = len(numsSorted)
print("Part 2: ", numsSorted[n - 1][0] * numsSorted[n - 2][0] * numsSorted[n - 3][0])