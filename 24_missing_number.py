nums = [1, 2, 3, 5]

n=5

total_sum = n*(n+1)//2
actual_sum = 0

for num in nums :
    actual_sum = actual_sum+num

missing = total_sum-actual_sum

print(missing)
