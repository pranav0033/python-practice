def bodymassindex(height, weight):
    return round(weight / (height ** 2), 2)

w = float(input("Enter Your Weight in KG: "))
h = float(input("Enter Your Height in Meters: "))

bmi = bodymassindex(h, w)
print(f"Your BMI is :{bmi}")

if bmi < 18.5:
    print("You are Underweight.")
elif 18.5 <= bmi <= 24.9:
    print("Your Weight is Normal.")
elif 25 <= bmi <= 29.9:
    print("You are Overweight.")
else:
    print("You are Obese.")

