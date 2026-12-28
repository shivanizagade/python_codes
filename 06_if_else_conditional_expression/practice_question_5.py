#write a program to check if name is present in list or not.

list=["shivani","harry","shubham","rohan","divya"]

print(type(list))

name=input("enter your name:")

if(name in list):
    print("your name is in list")
else:
    print("your name is not in list")
#case sensitive