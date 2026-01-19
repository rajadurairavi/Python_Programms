num  = int(input("Enter a number to check if prime or not : "))

if num >1 and all( num%i !=0 for i in range(2,num)):
    print("prime")
else : print("not prime")