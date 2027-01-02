# cook your dish here
n = int(input())
for i in range(n):
    a,b,c = map(int,input().split())
    nums = [a,b,c]
    nums.sort()
    print(nums[1])
