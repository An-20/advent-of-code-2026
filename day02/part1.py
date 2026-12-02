with open("input.txt") as file:
    program = file.read().strip()

s = "roygbv"
k = 0
n = 0
for w in program:
    d = (s.index(w) - n) % 6
    if d == 0:
        d = 6
    n += d

print(n)