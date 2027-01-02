t = int(input())

while t > 0:
    x, y, z = map(int, input().split())
    ans = x*5+y*10
    choc = ans//z
    print(choc)
    t -= 1
