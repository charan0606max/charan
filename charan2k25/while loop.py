##user input simulation
while True:
    user_input=input("enter 'exit' to stop")
    if user_input=='exit':
        print("logined")
        break
    else:
        print("try again")


#continue
for number in range(1,6):
    if number==3:
        print("skiping number 3")
        continue
    print("number:",number)
    
for number in range (1,10):
    if number%3==0:
        print("skipping x of 3")
        continue
    print("number:",number)