for _ in range(int(input())):
    n = int(input())
    x = list(map(int, input().split()))
    i = n - 2
    while i >= 0 and x[i] > x[i + 1]:
        i -= 1
    if i < 0:
        print(*range(1, n + 1))
    else:
        j = n - 1
        while x[j] < x[i]:
            j -= 1
        x[i], x[j] = x[j], x[i]
        x[i + 1:] = reversed(x[i + 1:])
        print(*x)