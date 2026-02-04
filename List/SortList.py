	# Sort a list manually
nums = [4, 2, 3, 1]
sorted_list = []
while nums:
    smallest = nums[0]
    for n in nums:
        if n < smallest:
            smallest = n
    nums.remove(smallest)
    sorted_list.append(smallest)
else:
    print("Sorted list:", sorted_list)