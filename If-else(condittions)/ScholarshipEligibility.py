gpa = 3.6
attendance = 85
projects = 3

if gpa >= 3.5 and attendance >=75 and projects >=2:
    print("Eligible for Scholarship ")
else:
    print("Not Eligible")


if gpa >= 3.9 or attendance >= 85:
    print("High Performer ")


marks = 80
has_certificate = True

if marks >= 70:
    if has_certificate:
        print("Admission Granted ✅")
    else:
         print("Certificate Required ")
else:
    print("Marks too low ")


score= 45

result = "Pass" if score >= 50 else "Fail"

print(result)
