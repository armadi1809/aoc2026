

def min_length(line):
    for candidate_len in range(1, len(line)):
        patt = ["?"] * candidate_len
        valid = True
        for i, c in enumerate(line):
            if c == "?":
                continue
            j = i % candidate_len
            if patt[j] == "?":
                patt[j] = c
                continue
            if patt[j] != c:
                valid = False
                break
        if valid:
            return candidate_len
    return len(line)


file = open("input.txt")
patterns = [line.strip() for line in file.readlines()]
min_lengths = [min_length(p) for p in patterns]
print("Part 1: ", sum(min_lengths))

# part 2
print("Part 2: ", min_length("".join(patterns)))

