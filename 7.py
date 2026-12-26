n=int(input())
s = ['6']*n

while True:
    a="".join(s)
    if s[0]=='8' and s[n-1]=='6' and '88' not in a and '6666' not in a:
        print(a)

    i=n-1
    while i>=0 and s[i]=='8':
        s[i]='6'
        i=i-1
    if i<0:
        break
    else:
        s[i]='8'
        
