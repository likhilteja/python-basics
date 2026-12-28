# Lesson 2: conditions and loops

# 1. if, elif, else
marks = int(input("Marks: "))
if marks >= 75:
    print("Distinction")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")

# 2. for loop (prints 1 to 5)
for i in range(1, 6):
    print(i)

# 3. while loop (prints 3, 2, 1)
count = 3
while count > 0:
    print(count)
    count -= 1

# 4. break and continue (prints 1 2 4 5)
for i in range(1, 10):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)

