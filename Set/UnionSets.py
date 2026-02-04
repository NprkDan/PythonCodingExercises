# Union of two sets
set1 = {"apple", "banana"}
set2 = {"cherry", "banana", "orange"}
union_set = set1 | set2
if len(union_set) == 4:
    print(union_set)
else:
    print("Union size mismatch.")