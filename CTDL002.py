from itertools import product

n, k = map(int, input().split())
a = list(map(int, input().split()))
ans = []
for bits in product([0, 1], repeat=n):
    sub = [a[i] for i in range(n) if bits[i]]
    if sum(sub) == k:
        ans.append(sub)
for s in ans:
    print(*s)
print(len(ans))