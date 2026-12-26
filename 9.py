t =int(input())
for _ in range(t):
    n,k=map(int, input().split())
    s=list(range(1,k+1))

    while True:
        print(*s, sep="", end=" ")

        i=k-1
        while i>=0 and s[i]==n-k+i+1:
            i=i-1
        if i<0:
            break
        else:
            s[i] = s[i] + 1
            j=i+1
            for j in range(i+1,k):
                s[j]=s[j-1]+1
    print()







