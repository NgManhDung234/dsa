n, k = map(int, input().split())
a = list(map(int, input().split()))
dp = [[0] * n for _ in range(k + 1)]
for i in range(n):
    dp[1][i] = 1
for l in range(2, k + 1):
    for i in range(n):
        for j in range(i):
            if a[j] < a[i]:
                dp[l][i] += dp[l - 1][j]
print(sum(dp[k]))