t = int(input())

while t > 0:
    x, y = map(int, input().split())
    if x==y:
        print(x)
    elif x>y:
        print(y)
    elif x<y:
        rem = y-x
        sum = x+rem*2
        print(sum)
    t -= 1
