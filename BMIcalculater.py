height = float(input("enter your height "))
weight = float(input("enter your weight"))

BMI = weight/(height/100)**2

if BMI<=18.4:
    print("you are underwweight")
elif BMI<=24.9:
    print("you are healthy")
elif BMI<=29.9:
    print("you are overwight")
else:
    print("you are severely abese")