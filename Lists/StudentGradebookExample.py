scores   = [85, 78, 90, 95, 72]
subjects = ["Math", "Physics", "English", "CS", "Chemistry"]

print("First:", subjects[0])
print("Last:", subjects[-1])


print("Highest:", max(scores))
print("Lowest:", min(scores))


average = sum(scores) / len(scores)
print("Average:", average)

subjects.append("AI")
scores.append(98)


print("Total subjects:", len(subjects))
print("All subjects:", subjects)