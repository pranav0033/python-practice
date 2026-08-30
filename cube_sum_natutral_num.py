
# num = int(input("Enter a number: "))
# if num < 0:
#     print("please enter a positive number. ")
# else:
#     sum = 0
#     while num > 0:
#         sum += num **3
#         num -= 1

#     print(sum)


def cube_sum_of_natrural_numbers(n):
    if n <= 0:
        return 0
    else:
        sum = 0
        while n > 0:
            sum += n **3
            n -= 1
    return sum

n = int(input("Enter a Number : "))
if n <= 0:
    print("Please Enter  positive Integer")
else:
    result = cube_sum_of_natrural_numbers(n)
    print(f"The cube sum of first {n} natural numbers is : {result} ")
