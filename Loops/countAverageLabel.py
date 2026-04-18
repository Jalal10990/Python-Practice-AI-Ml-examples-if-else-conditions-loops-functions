scores = [85, 92, 45, 78, 30]
count = 0

for score in scores:
    if score >=50:
        count += 1

print("Passed Students:", count)

total =0
for score in scores:
    total+= score
avg = count / len(scores)
print("Average:", avg)

labels=[]
for score in scores:
    if score >= 50:
        labels.append(1)
    else:
        labels.append(0)

print(labels)



