# write a program to calculate the grade of the student from the following scheme
''' 90 to 100 = ex
80 to 90 = a
70 t0 80 =b
60 to 70 = c 
50 t0 60 = d
less than 50 = fail

'''
mark=int (input("enter your marks:"))

if (mark<=100 and mark>=90):
    print("excellect,keep it up")
    grade="OUTSTANDING"

elif( mark<90 and mark>=80  ):
    print("you are passed ")
    grade="A"

elif(mark<80 and mark>=70):
     print("you are passed")
     grade="B"

elif(mark<70 and mark>=60):
     print("you are passed ")
     grade="C"

elif(mark<60 and mark>=50):
     print("you are passed")
     grade="D"

elif(marks<50):
     print("you are failed")


else:
     ("enter a vaild number")


print("your grade is :",grade)
