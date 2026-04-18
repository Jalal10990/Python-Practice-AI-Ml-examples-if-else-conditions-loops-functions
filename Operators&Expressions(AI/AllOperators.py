a = 20
b = 6

print(a + b)   
print(a - b)   
print(a * b)   
print(a / b)   
print(a // b)  # 3  → Floor division (removes decimal)
print(a % b)   # 2  → Remainder (20 = 6×3 + 2)
print(a ** b)  # 64000000 → 20 to the power 6
print(2 ** 10) # 1024 → 2 to the power 10

# COMPARISON OPERATORS (return True or False)
x = 85   

print(x > 80)    
print(x == 100)  
print(x != 50)  
print(x >= 85)  

# LOGICAL OPERATORS
has_attendance = True
gpa = 3.5

# AND: both conditions must be True
print(has_attendance and gpa > 3.0)   # True

# OR: at least one condition must be True
print(has_attendance or gpa > 4.0)    # True
