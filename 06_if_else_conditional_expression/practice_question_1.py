# find the greatest of four number entered by the user.

no1=int(input("enter the number 1:"))
no2=int(input("enter the number 2:"))
no3=int(input("enter the number 3:"))
no4=int(input("enter the number 4:"))

if (no1>no2 and no1>no3 and no1>no4):
    print(no1,"is the greatest number among 4")

elif (no2>no1 and no2>no3 and no2>no4):
    print(no2,"is the greatest number among 4")

elif (no3>no2 and no3>no1 and no3>no4):
    print(no3,"is the greatest number among 4")

elif (no4>no2 and no4>no3 and no4>no1):
    print(no4,"is the greatest number among 4")
    
else:
    print("error")