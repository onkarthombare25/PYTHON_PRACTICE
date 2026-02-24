import datetime
birth_year = int(input('enter your birth year'))
currentyear = datetime.date.today().year
age = currentyear - birth_year

print("your age is aproximately near", {age})