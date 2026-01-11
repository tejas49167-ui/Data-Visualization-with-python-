def Fibonacci(n) : 
    if n==0 or n==1 : 
        return 1 
    else : 
        return Fibonacci(n-1) + Fibonacci(n-2)

num = int(input("Enter the value of N ->"))

if num > 0 : 
    print("Fibinacci value is " ,end = "#")
    print(Fibonacci(num)) 
else : 
    print("Incorrect value ")