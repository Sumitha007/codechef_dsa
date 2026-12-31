n = int(input())
isPrime = True # Assume n is prime

i = 2
while i < n:
    if n%i==0:
        isPrime = False
        break
    i += 1
    
    if n<=1:
        isPrime = False
    
    
    
if isPrime:
    print('Yes')
else:
    print('No')