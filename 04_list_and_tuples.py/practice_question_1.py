#write a program to store seven fruits in a list entered by user
fruits=[]

fruit1=input("Enter first fruit name:")
fruit2=input("Enter second fruit name:")
fruit3=input("Enter thirdfruit name:")
fruit4=input("Enter fourth fruit name:")
fruit5=input("Enter fifth fruit name:")
fruit6=input("Enter sixth fruit name:")
fruit7=input("Enter seventh fruit name:")

fruits=[fruit1,fruit2,fruit3,fruit4,fruit5,fruit6,fruit7]
print(fruits)

#or
fruit1=input("Enter  fruit name:")
fruits.append(fruit1)
fruit2=input("Enter  fruit name:")
fruits.append(fruit2)
fruit3=input("Enter fruit name:")
fruits.append(fruit3)
fruit4=input("Enter  fruit name:")
fruits.append(fruit4)
fruit5=input("Enter fruit name:")
fruits.append(fruit5)
fruit6=input("Enter  fruit name:")
fruits.append(fruit6)
fruit7=input("Enter fruit name:")
fruits.append(fruit7)
print(fruits)