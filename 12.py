n, k=map(int, input().split())
a = list(map(int, input().split()))
s=list(range(1, k+1))
b = sorted(set(a))
m= len(b) 
while True:
    for num in s:
        print(b[num - 1], end=" ")
    print()
    i = k-1
    while i>=0 and s[i]==m-k+1+i:
        i=i-1
    if i<0:
        break
    else:
        s[i]=s[i]+1
        j=i+1
        for j in range(i+1, k):
            s[j]=s[j-1]+1
            

