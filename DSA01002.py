for _ in range(int(input())):
    n, k = map(int, input().split())
    x = list(map(int, input().split()))
    i = k - 1
    while i >= 0 and x[i] == n - k + i + 1:
        i -= 1
    if i < 0:
        print(*range(1, k + 1))
    else:
        x[i] += 1
        for j in range(i + 1, k):
            x[j] = x[j - 1] + 1
        print(*x)