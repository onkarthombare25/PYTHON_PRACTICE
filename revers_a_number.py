number = 5461
reversed1 = str(number)[::-1]
reversed_number = int(reversed1)
print(reversed_number)


# using recursion
def reverse_number(number, reversed_number=0):
    if number == 0:
        return reversed_number
    else:
        digit = number % 10  # Get last digit
        reversed_number = reversed_number * 10 + digit  # Add it to reversed number
        return reverse_number(number // 10, reversed_number)  # Call recursively

number = 21632
print(reverse_number(number))


#using built in function
number = 2345
reversed_number = int(''.join(reversed(str(number))))
print(reversed_number)