text = "mom"
rev= ""

for i in range(len(text)-1,-1,-1):
    rev+=text[i]

if text==rev :
    print("its palindrome")
else : print("its not a palindrome")
