# write a program to calculate a factorial of given number using for loop.
# 5!=5x4x3x2x1

n = int(input("enter a number :"))
product=1
for i in range (1,n+1):#
    product=product*i

print(product)