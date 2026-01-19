text  = "Hello world"
words = text.split()
result = ""
for word in words :
    rev_word = ""
    for ch in word :
        rev_word = ch + rev_word
    result = result + rev_word + " "

print(result)
