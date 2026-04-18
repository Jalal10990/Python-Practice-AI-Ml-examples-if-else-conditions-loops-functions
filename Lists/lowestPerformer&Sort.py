students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 92, 78, 95, 88]

min_score = min(scores)
index = scores.index(min_score)

print("Lowest Student:", students[index])
print("Score:", min_score)

# sorting descending order

combined = []

for i in range(len(students)):
    combined.append([scores[i], students[i]])

combined.sort(reverse=True)

for item in combined:
    print(item[1], item[0])
