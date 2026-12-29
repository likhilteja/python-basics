from collections import deque

# 1. Stack: last in, first out
def valid_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(valid_brackets("{[()]}"))   # True
print(valid_brackets("(]"))       # False

# 2. Queue: first in, first out
queue = deque(["Asha", "Ravi"])
queue.append("Meena")
print(queue.popleft())            # Asha

# 3. Binary search: sorted lists only, O(log n)
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(binary_search([2, 5, 8, 12, 16], 12))   # 3

# ---------- PRACTICE ----------
# Q1. Reverse a string using a stack
# Q2. Find the first position of 5 in [1, 5, 5, 5, 9]
# Q3. Find where to insert a number in a sorted list
# Q4. Build a queue using two stacks