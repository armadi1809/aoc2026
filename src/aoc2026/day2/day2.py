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
color_list = list(color_map.keys())

distance_traveled = 0
position = 0
moves_taken = 0
print("hereeee", len(directions))
while moves_taken != len(directions):
    direction_pos = position
    while directions_counter[color_list[direction_pos]] == 0:
        direction_pos = (direction_pos - 1) % 6


    
    directions_counter[color_list[direction_pos]] -= 1
    moves_taken += 1
    if direction_pos > position: 
        distance_traveled += direction_pos - position
    else:
        distance_traveled += (6 - position + direction_pos) 
    position = direction_pos
    print(moves_taken)

print("Part2: ", distance_traveled)


