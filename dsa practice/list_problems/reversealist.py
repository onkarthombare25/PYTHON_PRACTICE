list1 = [10,20,30,40,50,60,70]
# # using slicing
# print(list1[::-1])
# # using reverse function
# list1.reverse()
# print(list1)
# #using loop
rev = []
for i in range(len(list1)-1,-1,-1):
    rev.append(list1[i])

print(rev)

