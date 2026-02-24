user_input = input("Enter your prase")
phrase = (user_input.replace('of',"")).split()
a = ""

for word in phrase:
    a = a+word[0].upper()

print(f"acronym of {user_input} is {a}")


