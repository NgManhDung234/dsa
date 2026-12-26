n=int(input())
s=list(map(int, input().split()))
s.sort()

while True:
    print(*s)
    i=n-2
    while i>=0 and s[i]>=s[i+1]:
        i=i-1
    if i<0:
        break
    else:
        j=n-1
        while s[j]<=s[i]:
            j=j-1
        s[i], s[j]=s[j],s[i]
        s[i+1:]=reversed(s[i+1:])


