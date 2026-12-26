t = int(input())
for _ in range (t):
    n= int(input())
    s=['A']*n

    while True:
        print("".join(s), end=" ")

        i=n-1
        while i>=0 and s[i]=='B':
            s[i]='A'
            i=i-1
        if i<0:
            break
        else:
            s[i]='B' 
    print()