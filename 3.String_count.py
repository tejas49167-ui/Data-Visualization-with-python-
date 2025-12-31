
n = input("Enter here input : ") 
upper_case = lower_Case  = digits = 0 
print("Given sentence has ",len(n.split()) ,"words")

for i in n : 
    if i.isdigit() : 
        digits +=1 
    elif i.islower() : 
        lower_Case +=1 
    elif i.isupper() : 
        upper_case +=1 
print(f"Given sentence has  {upper_case} Upper case , {digits} digits and {lower_Case} lower case")