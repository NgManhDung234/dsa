t=int(input())
for _ in range(t):
    s=list(input().strip())
    s.sort()
    n=len(s)
    while True:
        print("".join(s), end=" ")

        i = n-2
        while i>0 and s[i]>=s[i+1]:
            i=i-1
        if i<0:
            break
        else:
            j=n-1
            while s[j]<=s[i]:
                j=j-1
            s[i], s[j]=s[j], s[i]
            s[i+1:]=reversed(s[i+1:])


    