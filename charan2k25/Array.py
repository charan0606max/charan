#Array in INTEGER

import array
nums = array.array('i',[1,2,3,4,5])
print(nums)

#Array in float
import array
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

#Accessing elements (index.ing)
nums = array.array('i',[10,20,30])
print(nums[0])
print(nums[2])

#Slicing import
nums =  array.array('i',[10,20,30,40])
print(nums[1:4])
print(nums[::-1])

#Adding elements
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)


#INSERT AT SPECIFIC INDEX . INSERT(INDEX,VALUE)
nums.insert(1,10)
print(nums)

#Removing elements
nums.remove
print(nums)


#Removing element by index
del nums[0]
print(nums)

#BASIC OPERATIONS ON ARRAYS
nums = array.array('i',[1,2,3,4,5,6,7,8,9])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))