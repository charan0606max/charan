#even
for number in range(1,10):
    if number%2==0:
        print(number,"first even number")
        break

#in list first even number
numbers=[1,10,3,4,5,6]
for num in numbers:
    if num%2==0:
        print("is the first even number in the list:",num)
        break
else:
    print("no even number in the list")