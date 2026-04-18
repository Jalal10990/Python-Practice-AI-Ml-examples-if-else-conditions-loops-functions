students   = ["Ali", "Sara", "Ahmed", "Fatima", "Usman"]
scores     = [85, 92, 78, 95, 88]
mixed      = ["Ali", 21, 3.75, True]   # any types allowed
empty_list = []                    

# INDEXING (accessing items)

print(students[0])
print(students[1])   
print(students[4])
print(students[-1]) # last item
print(students[-2])   # second to last

# SLICING (getting a portion)

print(students[1:3])
print(students[0:3])  # ['Ali','Sara','Ahmed'] → first 3
print(students[2:])   # from index 2 to end
print(students[:3])   # from start to index 2

# MODIFYING LISTS

students.append("Zara")        # Add to end
students.insert(1, "Bilal")    # Insert at index 1
students.remove("Ahmed")       # Remove by value
popped = students.pop()        # Remove & return last item
students[0] = "ALI"  #change

# USEFUL OPERATIONS

print(len(scores))             # how many items
print(max(scores))             # highest value
print(min(scores))             # lowest value
print(sum(scores))             # total
print(sum(scores)/len(scores)) # average

# CHECKING MEMBERSHIP

print("Ali" in students)       # True
print("John" in students)     # False

# SORTING
scores.sort()                  # Sort ascending 
scores.sort(reverse=True)      # Sort descending 