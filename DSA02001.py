for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    while a:
        print('[' + ' '.join(map(str, a)) + ']')
        a = [a[i] + a[i + 1] for i in range(len(a) - 1)]