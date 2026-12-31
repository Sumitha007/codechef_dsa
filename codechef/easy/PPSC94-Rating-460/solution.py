# cook your dish here
N = int(input())
sum = 0
while N>0:
    if N%2 == 0:
        sum += N
    N = N-1
print(sum)
        