# write a program to print whether the number is given prime or notusing for loop.
n = int (input("Enter a number :"))

for i in range(2,n):
    if (n%i)==0:
        print(n,":number is not prime")
        break

else:
        print(n,":number is prime")
     