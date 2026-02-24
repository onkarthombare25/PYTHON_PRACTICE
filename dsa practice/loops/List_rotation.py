list1 = [1,2,3,4,5,6,7,8,9]
steps = int(input("how many steps do you want to ratate the list"))
steps = steps %len(list1)
rotated_list = list1[-steps:] + list1[:-steps]
print(rotated_list)