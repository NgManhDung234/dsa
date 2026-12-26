for _ in range(int(input())):
    s = input().strip()
    print(bin(int(s, 2) + 1)[2:].zfill(len(s))[-len(s):])