t= int(input())

for _ in range(t):
    n,k=map(int, input().split())
    s = ['0']*n

    while True:
        if s.count('1') == k:
            print("".join(s))

        i=n-1
        while i>=0 and s[i]=='1':
            s[i]='0'
            i=i-1
        if i<0:
            break
        else:
            s[i]='1'

