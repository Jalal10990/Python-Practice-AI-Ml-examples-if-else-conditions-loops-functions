data = {
    "s1": {"marks": 85, "attendance": 80},
    "s2": {"marks": 40, "attendance": 60},
    "s3": {"marks": 75, "attendance": 90}
}

for key, value in data.items():
    if value["marks"] >= 50 and value["attendance"] >= 75:
         print(key, "Pass")
    else:
        print(key, "Fail")

        # dictionary to list feature

        features = list(data.values())
print(features)