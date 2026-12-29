# 1. List: ordered, can change
marks = [70, 85, 60]
marks.append(90)          # add at end
marks[0] = 75             # change (counting starts at 0)
marks.remove(60)          # remove a value
print(marks, len(marks))  # [75, 85, 90] 3
print(marks[-1])          # 90, the last item
print(marks[0:2])         # [75, 85], slicing
for m in marks:
    print(m)

# 2. Tuple: ordered, cannot change
point = (10, 20)
x, y = point

# 3. Set: unique values only
nums = {1, 2, 2, 3}
print(nums)               # {1, 2, 3}

# 4. Dictionary: key and value pairs
student = {"name": "Likhil", "year": 2026}
student["cgpa"] = 6.14             # add
print(student.get("city", "NA"))   # safe lookup
for key, value in student.items():
    print(key, value)

