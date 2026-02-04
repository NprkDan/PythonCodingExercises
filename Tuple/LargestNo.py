# Find the largest number
nums = (3, 5, 9, 2)
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
else:
    print("Largest number:", largest)