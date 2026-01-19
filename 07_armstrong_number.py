
rem = 0
rev = 0
num = 153
Number = num

while num > 0:

    rem = num%10
    rev = rev+(rem*rem*rem)
    num = num//10

if Number == rev :
    print(f"the given number {Number} is Amstrang as {rev}")
else : print(f"the given number {Number} is not Amstrang as {rev}")

