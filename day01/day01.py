from collections import Counter

with open("input.txt") as file:
    lines = file.readlines()
    nums = [int(x) for x in lines]

c = Counter(nums)
c = list(c.items())
c = sorted(c, key=lambda x: x[1])
most = [x[0] for x in c[-1:-4:-1]]
print("part 1:", most[0] * most[1] * most[2])

least = [x[0] for x in c[:3]]
print("part 2", least[0]*least[1]*least[2])
