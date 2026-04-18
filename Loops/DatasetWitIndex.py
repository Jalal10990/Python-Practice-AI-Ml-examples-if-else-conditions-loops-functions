students = ["Ali", "Sara", "Ahmed"]
scores = [85, 92, 78]

for i, score in enumerate(scores):
    print(students[i], "sclred", score)

model = {
    "layers": 3, "neurons": 128, "lr": 0.01
}
for key, value in model.items():
    print(key, "=", value)


scores = [85, 92, 78, 95, 88]
first = second = -1

for score in scores:
    if score> first:
        second = first
        first = score
    elif score> second and score != first:
        second = score
print("Second Hiesest:", second)


avg = sum(scores) / len(scores)
count = 0

for score in scores:
    if score > avg:
        count += 1

print("Average:", avg)
print("Count > Avg:", count)