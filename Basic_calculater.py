# for arithmatic operation building functions

def addition(a,b):
    return a+b

def substraction11(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    return a//b


#display menu bar
print("enter one for addition : '1'")
print("enter one for substraction : '2'")
print("enter one for multilication : '3'")
print("enter one for division : '4'")

input_number = input('enter option above available : ')

if input_number in  ('1','2','3','4'):
    a = int(input('enter a number for a:'))
    b = int(input("enter number for b :"))

    if input_number == '1':
        print(addition(a, b))
    elif input_number == '2':
        print(substraction11(a,b))
    elif input_number == '3':
        print(multiplication(a,b))
    elif input_number == '4':
        print(division(a,b))
else:
    print("input is invalid")


