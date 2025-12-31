from difflib import SequenceMatcher 

str1 = input("Enter String 1 ")
str2 = input("Enter string 2 ")

sim = SequenceMatcher(None,str1,str2).ratio() 


print("Similarity beween strings " + str1+str2 + "is" ,sim*100)