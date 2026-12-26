from itertools import product

n = int(input())
for s in product('01', repeat=n):
    if s == s[::-1]:
        print(" ".join(s))

