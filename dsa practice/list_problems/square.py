number = [1,2,3,4,5,6,7,8,9]
squre = []
for i in number:
    squre.append(i*i)

print(squre)
#using list comprehenssion
res  = [x*x for x in number]
print(res)