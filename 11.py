t = int(input())
for _ in range(t):
    n, k= map(int, input().split())
    s = list(map(int, input().split()))
    a = list(range(1, k+1))
    dem =1

    while True:
        if s == a:
            print(dem)
            break
        i=k-1
        while i>=0 and a[i]==n-k+i+1:
            i=i-1
        if i<0:
            break
        else:
            a[i]=a[i]+1
            j=i+1
            for j in range(i+1, k):
                a[j]=a[j-1]+1
        dem= dem+1




