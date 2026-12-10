#------------- For Loop 1 to 20-------------#

print("--- 1 to 20 ---")
for loop in range(1, 21):
    print(loop, end=" ")
print("\n")


#------------- Multiplication Table -------------#

print("--- Multiplication Table ---")
num = int(input("Enter a number for table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


#------------ Even Numbers 1 to 50  -------------#

print("\n--- Even Numbers from 1 to 50 ---")
n = 2
while n <= 50:
    print(n, end=" ")
    n += 2