# write a program to print the pattern n=3
#   *
#  ***
# *****

n=int (input("enter a number :"))  

for i in range (1,n+1):
    print(" "* (n-i),end=" ")# end="", called as end equal to this it doesnot give any new line it is argument of print statement.
    print("*"*(2*i-1),end=" ")
    print(" ")