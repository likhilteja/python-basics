# 1. Write ("w" replaces old content)
with open("notes.txt", "w") as f:
    f.write("Python\n")

# 2. Append ("a" adds to the end)
with open("notes.txt", "a") as f:
    f.write("SQL\n")

# 3. Read line by line
with open("notes.txt") as f:
    for line in f:
        print(line.strip())

# 4. Handle errors
try:
    n = int(input("Number: "))
    print(100 / n)
except ValueError:
    print("Enter a whole number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Success")      # runs only if no error
finally:
    print("Done")         # always runs

# 5. Raise your own error
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-1)
except ValueError as e:
    print(e)

