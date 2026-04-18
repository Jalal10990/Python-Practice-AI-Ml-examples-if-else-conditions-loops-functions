students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 9, 78, 5, 88]

count = 0
for score in scores:
    if score >= 50:
        count += 1
print("PassedStudents: ", count)

# create pass fail labels

labels = []
for score in scores:
    if score >= 50:
        labels.append(1)
    else:
        labels.append(0)
print(labels)