a=int(input("enter your age:"))

# if statement no 1
if(a%2==0):
  print("age is even")
# end of if statement 

# if statement no 2     
if(a>=18):
   print ("you are above the age of consent!")

elif(a<0):
   print("age cannot be negative,invalid age!") 

else:
   print ("you are below the age of consent!")    

# end of if statement 2
print("end of program")