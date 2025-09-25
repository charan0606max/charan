#*type converstions
 #1.list to tuple
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#2.tuple to list(for modifying the elements)
my_tuple=(5,6,7)
my_list=list(my_tuple)
print(my_list)
print(type(my_list))

#3.list to set(remove duplicates)
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))

#4.set to list
my_set={10,20,30}
my_list=list(my_set)
print(my_list)
print(type(my_list))

#5.dictonary to list of keys
student={'name':'jhon','age':20,'grade':'A'}
keys_list=list(student.keys())
print(keys_list)

#6.dictionary to list of values
student={'name':'jhon','age':20,'grade':'A'}
values_list=list(student.values())
print(values_list)

#7.dictionary to list of items(tuples of key value pairs)
student={'name':'jhon','age':20}
items_list=list(student.items())
print(items_list)