# 1. Define and call
def greet():
    print("Hello")

greet()

# 2. Parameters and return
def add(a, b):
    return a + b          # sends the result back

total = add(3, 4)
print(total)              # 7

# 3. Default and keyword arguments
def intro(name, role="developer"):
    return f"{name} is a {role}"

print(intro("Asha"))                # Asha is a developer
print(intro(role="tester", name="Ravi"))

# 4. Return more than one value
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 9, 1])
print(low, high)                    # 1 9

# 5. Scope: variables made inside stay inside
def square(n):
    result = n * n
    return result

print(square(5))                    # 25
