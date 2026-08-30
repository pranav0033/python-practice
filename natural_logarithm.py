import math

num = float(input("Enter a Number: "))

if num <= 0:
    print("Enter a Positive Number.")
else:
    result = math.log(num)
    print(f"The Natural log of {num} is: {result}")
