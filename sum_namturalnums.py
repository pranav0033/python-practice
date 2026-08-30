# limit = int(input("Enter a limit: "))
# sum = 0
# for i in range(1,limit +1):
#     sum +=i
    
# print(f"Sum Of Natural Numbers up to Limit: {limit} is {sum}")

num = int(input("Enter a number: "))
if num < 0:
    print("please enter a positive number. ")
else:
    sum = 0
    while num > 0:
        sum += num **3
        num -= 1

    print(sum)

