num = int(input("Please enter the number for finding the sum : "))
sum = 0

while num > 0 :
    rem = num%10
    sum = sum+rem
    num = num//10

print(f"the sum is {sum}")