a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
