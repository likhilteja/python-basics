class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# 1. Build a list from values
def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)     # add at the front
    return head

# 2. Walk through it
def show(head):
    while head:
        print(head.value, end=" -> ")
        head = head.next
    print("None")

# 3. Reverse it: a very common interview question
def reverse(head):
    prev = None
    while head:
        nxt = head.next          # save the rest
        head.next = prev         # turn the link around
        prev = head
        head = nxt
    return prev

# 4. Middle node: slow and fast pointers
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next         # one step
        fast = fast.next.next    # two steps
    return slow.value if slow else None

head = build([1, 2, 3, 4, 5])
show(head)                       # 1 -> 2 -> 3 -> 4 -> 5 -> None
print(middle(head))              # 3
show(reverse(head))              # 5 -> 4 -> 3 -> 2 -> 1 -> None

