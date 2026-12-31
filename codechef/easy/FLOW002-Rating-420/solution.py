# cook your dish here

T = int(input())
for i in range(T):
    A,B = map(int,input().split())
    rem = A%B 
    print(rem)