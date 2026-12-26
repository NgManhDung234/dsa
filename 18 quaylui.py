def dayso(s):
    print("[" + " ".join(map(str, s)) + "]")
    if len(s) == 1:
        return
    b=[]
    for i in range(len(s) - 1):
        b.append(s[i] + s[i + 1])
    dayso(b)

t=int(input())
for _ in range(t):
    n=int(input())
    s=list(map(int, input().split()))
    dayso(s)

