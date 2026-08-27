a = int(input("Enter the value of first variable: "))
b = int(input("Enter the value of Second variable: "))
print(f"Without Swaping: a = {a}, b = {b}")
c = a
a = b
b = c
print(f"Swaped variables: a = {a}, b = {b}")


a = 5
b = 10
a, b = b, a
print("after Swaping: ")
print("a =",a)
print("b =",b)

