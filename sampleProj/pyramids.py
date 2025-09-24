n = int(input("Enter the number of rows: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2 * i - 1))

##################################################FLOYD'S TRIANGLE##################################################
n = int(input("Enter the number of rows: "))

num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
##################################################INVERTED FLOYD'S TRIANGLE##################################################
n = int(input("Enter the number of rows: "))
num = 1
for i in range(n, 0, -1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()