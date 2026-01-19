nums = [1, 2, 3, 2, 4, 1]
unique = []

for num in nums :
    if num not in unique:
        unique.append(num)

print(unique)
