t=int(input())
for _ in range(t):
    n,k=map(int, input().split())
    s= list(map(int, input().split()))

    i=k-1
    old = s.copy()
    while i>=0 and s[i]==n-k+i+1:
        i=i-1
    if i<0:
        print(k)
    else:
        s[i]=s[i]+1
        j=i+1
        for j in range(i+1, k):
            s[j]=s[j-1]+1
        a=0
        for num in old:
            if num not in s:
                a=a+1
        print(a)
       
        
