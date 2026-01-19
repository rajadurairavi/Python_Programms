nums = [10, 45, 23, 89, 12]
min_num = nums[0]

for num in nums:
    if num < min_num:
        min_num = num

print("Minimum:", min_num)
