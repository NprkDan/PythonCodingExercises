# Count occurrences of 2
nums = [2, 3, 2, 4, 2]
count = 0
for n in nums:
    if n == 2:
        count += 1
else:
    print("2 appears", count, "times.")