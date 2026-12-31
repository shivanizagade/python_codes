# write a program to print an table of an number in reverse order.
'''
i want 10 on the place of 1 to print reverse table
10 on 1
9 0n 2
8 0n 3
.
..
.
.

. and so on ...
so addition on both number is 11 so if we minus 11 from i we will get the ans
'''

n = int(input("enter a number:"))
for i in range(1,11):
    print (f"{n} x {11-i} = {n*(11-i)}" )