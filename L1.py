print(" Hello")
my_list =[1, 24,7,35, 2,7,5,17,3]
your_list=["gene1", "gene2", "gene3", "gene4", "gene5"]

print(my_list)
my_list.append(99)
print(my_list)

my_list.sort()
print(my_list)
my_list.pop(1)
print(my_list)
print(len(my_list))
print(max(my_list))
print(min(my_list))
#new_list = my_list.append(your_list)      this is wrong and gives back NONE but why????     
#print(new_list)

del my_list[1:6]
print(my_list)