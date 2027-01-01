# cook your dish here
T = int(input())
for i in range(1,T+1):
    sum = 0
    n = int(input())
    while n>0:
        digit = n%10
        sum += digit
        n = n//10
    print(sum)