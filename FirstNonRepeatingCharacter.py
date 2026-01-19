Text = "aabbdjsanxcnqinqxxxyyz"
freq = {}

for ch in Text :
    if ch not in freq:
        freq[ch] = 1
    else : freq[ch] = freq[ch]+1

for ch in Text :
    if freq[ch] == 1:
        print(ch)
        break
