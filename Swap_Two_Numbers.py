# Swap two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"Before swap: a={a}, b={b}")

# Python way - elegant!

#a,b = b,a
temp = a
a=b
b=temp

print(f"After swap: a={a}, b={b}")