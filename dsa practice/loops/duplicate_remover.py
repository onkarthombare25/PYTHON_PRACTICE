list1 = [1,2,2,1,3,4,4,6,6]
unique_list = []
for i in list1:
    if i not in unique_list:
        unique_list.append(i)
print(list1)
print(unique_list)