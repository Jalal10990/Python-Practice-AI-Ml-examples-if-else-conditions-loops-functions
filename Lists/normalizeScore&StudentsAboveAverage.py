students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 92, 78, 95, 88]

normalized = []

for score in scores:
    normalized.append(score/100)

print(normalized)


# ML concept feature scaling

# Find Students Above Average

avg = sum(scores) / len(scores)

for i in range(len(scores)):
    if scores[i] > avg:
        print(students[i], scores[i])

# combine students + scores (Dataset Row)

dataset = []
for i in range(len(students)):
    dataset.append([students[i], scores[i]])

print(dataset)  