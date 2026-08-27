def add(x,y):
    return x + y
def subtraction (x,y):
    return x - y
def multiplication(x,y):
    return x*y
def division(x,y):
    return x / y

print("Select Operation. ")
print("1.Add")
print("2.Subtraction")
print("3.multipication")
print("4.dividion")

while  True:
    choice = input("Enter a choice(1/2/3/4): ")

    if choice in ('1','2','3','4'):
        try:
            num1 = float(input("Enter a first number: "))
            num2 = float(input("Enter a Second Number: "))
        except ValueError:
            print("Invalid input. please enter a number.")
            continue
        if choice == '1':
            print(f"{num1} + {num2} = {num1+num2}")
        elif choice =='2':
            print(f"{num1} - {num2} = {num1-num2}")
        elif choice == '3':
            print(f"{num1} * {num2} = {num1*num2}")
        elif choice =='4':
            print(f"{num1} / {num2} = {num1/num2}")


        next_calculation = input("Let's do Next Calculation(Yes/No): ")
        if next_calculation == 'No':
            break
    else:
        print("Invalid Input")
        










