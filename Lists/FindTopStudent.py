students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 92, 78, 95, 88]

max_score = max(scores)
index = scores.index(max_score)
top_student = students[index]

print("Top Student: ", top_student)
print("Score: ", max_score)