# Average of a numbers entered by the user

scores = input("Enter the scores separated by spaces: ")
scores_list = [float(score) for score in scores.split()]
total = sum(scores_list)
average = total / len(scores_list)
print(f"The average of the scores is: {average}")