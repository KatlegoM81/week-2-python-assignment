#creating a list of intergers 
my_list = [number*10 for number in range(1,5)]
# a second list with intergers
my_list2 = [50, 60, 70]
#inserting the number 15 in the first list
my_list.insert(1, 15)
#combining the 2 lists
my_list.extend(my_list2)
#removing the last number of the list
my_list.pop()
#sorting the list in ascending order
my_list.sort()
print(my_list)
print(my_list.index(30))