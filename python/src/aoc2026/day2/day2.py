from typing import Counter

file = open("input.txt")
directions = file.readline()

color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
current_pos = 0
for d in directions: 
    current_pos_n = current_pos % 6
    direction_pos = color_map[d]
    if direction_pos > current_pos_n:
        current_pos += direction_pos - current_pos_n
    else:
        current_pos += (6 - current_pos_n + direction_pos)

print("Part 1: ", current_pos)

directions_counter = Counter(directions)
part2_res = directions_counter["r"] * 6 + (5 + (directions_counter["v"] - 1) * 6) + (5 + (directions_counter["b"] - 1) * 6) + (5 + (directions_counter["g"] - 1) * 6) + (5 + (directions_counter["y"] - 1) * 6) + (5 + (directions_counter["o"] - 1) * 6) 
print("Part 2: ", part2_res)



