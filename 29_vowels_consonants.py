text = "Rajadurai"
vowels = "AEIOUaeiou"

vowels_count = 0
constants_count = 0

for ch in text :
    if ch.isalpha :
        if ch in vowels:
            vowels_count +=1
        else : constants_count +=1

print(vowels_count)
print(constants_count)




