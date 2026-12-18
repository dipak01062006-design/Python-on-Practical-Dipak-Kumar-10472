total = 0
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)

def list_sum(a):
    if not a:
        return 0
    return a[0] + list_sum(a[1:])

def search(a, key):
    if not a:
        return -1
    mid = len(a)//2
    if a[mid] == key:
        return mid
    if key < a[mid]:
        return search(a[:mid], key)
    return search(a[mid+1:], key)

def power(a, b=2):
    return a**b

def scope():
    local = 100
    print("Local:", local, "Global:", total)

def pipeline(a):
    a = list(filter(lambda x: x >= 0, a))
    a = list(filter(lambda x: x % 2 == 0, a))
    b = list(map(lambda x: x*0.9, a))
    c = list(map(lambda x: x**2, b))
    print("Clean:", a)
    print("Discount:", b)
    print("Squared:", c)

while True:
    print("\n1.Fibonacci 2.Factorial 3.List Sum")
    print("4.Binary Search 5.Functions 6.Pipeline 7.Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 7:
            break

        if ch == 1:
            n = int(input("Enter n: "))
            print([fib(i) for i in range(n)])

        elif ch == 2:
            n = int(input("Enter n: "))
            print("Factorial:", fact(n))

        elif ch == 3:
            a = list(map(int, input("Enter list: ").split()))
            print("Sum:", list_sum(a))

        elif ch == 4:
            a = sorted(list(map(int, input("Enter list: ").split())))
            k = int(input("Search: "))
            print("Index:", search(a, k))

        elif ch == 5:
            print("Default:", power(5))
            print("Keyword:", power(a=5, b=3))
            total += 1
            scope()

        elif ch == 6:
            a = list(map(int, input("Enter list: ").split()))
            pipeline(a)
            total += 1

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input!")

print("Total operations:", total)
print("Program ended!")
