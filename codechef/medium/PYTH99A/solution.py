# Count how many 'o's are present in the string using a 'for' loop and 'if' condition

string = 'bolloon'

count_o = 0  

for i in range(len(string)):
    if string[i] == 'o':
        count_o = count_o+1
print(count_o)