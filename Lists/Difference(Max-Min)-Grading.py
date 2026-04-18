students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 92, 78, 95, 88]


# Range of data
# Used in normalization

max_score = max(scores)
min_score = min(scores)

difference = max_score - min_score

print("Difference:", difference)

# grading
grades = []

for score in scores:
    if score >= 90:
        grades.append("A")
    elif score >= 75:
        grades.append("B")
    else:
        grades.append("C")

print(grades)