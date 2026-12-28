# Lesson 1: variables, data types, input and output

# 1. Printing
print("Hello, world")

# 2. Variables and data types
name = "Likhil"   # str
age = 22       # int
height = 5.9      # float
graduate = True    # bool

print(name, age, height, graduate)
print(type(age))

# 3. Operators
a, b = 17, 5
print(a + b, a - b, a * b)
print(a / b)    # division
print(a // b)   # whole-number division
print(a % b)    # remainder
print(a ** 2)   # power

# 4. Input and f-strings
user = input("Your name: ")
age = int(input("Your age: "))
print(f"Hi {user}, next year you'll be {age + 1}")