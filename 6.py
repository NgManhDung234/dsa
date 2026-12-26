t= int(input())
for _ in range (t):
    n= int(input())
    s = ['A']*n

    while True:
        a= "".join(s)
        if s[0] == 'H' and s[n-1] == 'A' and "HH" not in a:
            print(a)

        i=n-1
        while i>=0 and s[i]=='H':
            s[i]='A'
            i=i-1
        if i<0:
            break
        else:
            s[i]='H'