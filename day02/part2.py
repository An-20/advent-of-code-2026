from collections import Counter

with open("input.txt") as file:
    program = file.read().strip()

wps = dict(Counter(program))
n = 0
s = "roygbv"
while wps:
    dist = lambda w: (s.index(w) - n) % 6 if (s.index(w) - n) % 6 != 0 else 6
    o = sorted(wps.items(), key=lambda x: dist(x[0]))
    chosen = o[-1][0]
    wps[chosen] -= 1
    n += dist(chosen)
    wps = {k: v for k, v in wps.items() if v}

print(n)