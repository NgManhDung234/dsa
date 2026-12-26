def dayso(s):
    if len(s)>1:
        b=[]
        for i in range(len(s)-1):
            b.append(s[i]+s[i+1])
        dayso(b)
    print("[" + " ".join(map(str, s)) + "]", end=" ")
t = int(input())
for _ in range(t):
    n=int(input())
    s=list(map(int, input().split()))
    dayso(s)
    print()
    