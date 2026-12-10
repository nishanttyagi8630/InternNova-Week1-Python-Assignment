#------------- Functions -------------#

def find_square(num):
    return num * num

def find_average(a, b, c):
    return (a + b + c) / 3

#------------- Input or call for Square -------------#

num = float(input("Enter a number for square: "))
print("Square is:", find_square(num))

#------------- 3 Input or call for Average -------------#

n1 = float(input("\nEnter first number: "))
n2 = float(input("\nEnter second number: "))
n3 = float(input("\nEnter third number: "))
print("Average is:", find_average(n1, n2, n3))