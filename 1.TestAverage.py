l = [] 
for i in range(3): 
    mark = input('Enter a obtained marks ')
    l.append(mark)
l.sort(reverse=True)
print(f"The best of two marks are {l[0]} and  {l[1]}")