students = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores   = [85, 92, 78, 95, 88]

# Sort scores
# Pick second largest
# Find its index → get student

sorted_scores = sorted(scores, reverse= True)

second_highest = sorted_scores[1]

index = scores.index(second_highest)
student = students[index]

print("Second Highest Student:", student)
print("Score:", second_highest)