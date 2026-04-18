
total = 100
pass_mark = 50
dist_mark = 75

score = 76



passed = score >= 50

percentage = (score /total) * 100
passed = score >= pass_mark
distinction = score >= dist_mark
remaining = total -score

print("Score:", score, "/ 100")
print("Percentage:", percentage, "%")
print("Passed:", passed)
print("Distinction:", distinction)
print("Marks remaining for 100:", remaining)