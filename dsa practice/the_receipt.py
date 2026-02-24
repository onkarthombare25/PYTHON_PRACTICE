
#get inputs 
name = input("what is your item ")
price =int( input("enter the price of item"))
quantity = int(input("enter the quantity"))


#calculation
total = price * quantity
tax = total * 0.05
totalbill = total + tax


# 3. Print Output
print("-" * 20)
print(f"Item: {name}")
print(f"Subtotal: ${total}")
print(f"Tax (5%): ${tax}")
print("-" * 20)
print(f"TOTAL: ${totalbill}")
