from collections import Counter 

got = input("enter a value : ")

if got==got[::-1] : 
    print("It is",end = " ")
else : 
    print("It is not a",end = " ")
print("Palindrome ")

d = Counter(got)

for i in d : 
    print(i , "repeated" , d[i] , "times")
