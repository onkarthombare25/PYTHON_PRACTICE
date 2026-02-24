numbers= [10,20,30,40,50,60,70]
print(max(numbers))
print(min(numbers))
# using loop
a = 0
for i in numbers:
    if i > a:
        a = i
print(a)
for i in numbers:
    if i < a:
        a = i
print(a)