list1 = [45,75,45,12,32,45,78,95,78,41]
print(max(list1))
print(min(list1))
num1 = 0
for i in list1:
    if num1 < i:
        num1 = i

print(num1)
for i in list1:
    if num1 > i:
        num1 = i

print(num1)
