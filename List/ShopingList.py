	# Adding items to a shopping list
shopping_list = []
items = ["milk", "bread", "eggs", "butter"]
i = 0
while i < len(items):
    shopping_list.append(items[i])
    print("Added:", items[i])
    i += 1
else:
    print("Shopping list complete:", shopping_list)

    	
# Check if an item exists
fruits = ["apple", "banana", "cherry"]
if "banana" in fruits:
    print("Item found in list.")
else:
    print("Item not in list.")

 # Remove all items from the list
numbers = [1, 2, 3]
while numbers:
    removed = numbers.pop()
    print("Removed:", removed)
else:
    print("All items removed. List is empty:", numbers)

 