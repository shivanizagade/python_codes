# write a program to find out whether a student is passed or not if it requires 40% and atleast 33% in each subject to pass.

maths=int(input("enter the maths marks:"))
science=int(input("enter the science marks:"))
physics=int(input("enter the physics marks:"))

avg = ((maths+science+physics)/300)*100

if(avg>40 and maths>=33 and science>=33 and physics>=33 ):
    print("you are passed!",avg)

else:
    print("you are failed !",avg)