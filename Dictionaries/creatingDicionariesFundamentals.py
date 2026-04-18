student = {"name": "Shah Jalal",
           "age": 21,
           "gpa": 3.36,
           "university": "COMSATS",
           "subjects": ["Math", "AI", "DSA"],
           "active": True
           }

# ACCESSING VALUES
print(student["name"])
print(student["gpa"])
print(student["subjects"])
print(student["subjects"][0])

# Safe access with .get() — no error if key missing

print(student.get("phone")) 
# none error key is missing
print(student.get("phone","Not provided"))
# default value

# MODIFYING A DICTIONARY

student["age"] = 22
# del student["active"]
student["phone"] = "+92-300-1200567"   # Add new key

# VIEWING KEYS, VALUES, ITEMS

print(student.keys())

print(student.values())

# NESTED DICTIONARY

university_db ={
    "student_001": {"name": "Ali",  "gpa": 3.75},
    "student_002": {"name": "Sara", "gpa": 3.90},
    "student_003": {"name": "Ahmed","gpa": 3.45},
}

# # Accessing nested data
print(university_db["student_002"]["name"])
print(university_db["student_002"]["gpa"])

# CHECK IF KEY EXISTS
print("name" in student)