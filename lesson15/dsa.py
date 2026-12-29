# 1. Bubble sort: swap neighbours, O(n²)
def bubble_sort(nums):
    a = nums[:]                      # copy
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:              # already sorted
            break
    return a

# 2. Merge sort: split, sort, merge, O(n log n)
def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

nums = [5, 2, 8, 1, 9]
print(bubble_sort(nums))             # [1, 2, 5, 8, 9]
print(merge_sort(nums))              # [1, 2, 5, 8, 9]

# 3. Python's built-in sort with a key
people = [("Asha", 82), ("Ravi", 67)]
print(sorted(people, key=lambda p: p[1], reverse=True))

