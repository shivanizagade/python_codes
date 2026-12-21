text = "python programming"

print(text.find("programming"))
print(text.index("p"))
print(text.count("p"))
print(text.startswith("python"))
print(text.endswith("ing"))

name = "   Shivani   "

print(name.strip())
print(name.lstrip())
print(name.rstrip())

 #replace() – Replaces one string with another.
text = "I love Java"

print(text.replace("Java", "Python"))

#split() – Converts a string into a list.

text = "apple,banana,mango"

print(text.split(","))

#join() – Joins list elements into a string.
fruits = ["apple", "banana", "mango"]

print("-".join(fruits))

#Checking functions
#These functions return True or False.
#Function	Meaning
#isalpha()	Checks whether all characters are alphabets
#isdigit()	Checks whether all characters are digits
#isalnum()	Checks whether all characters are letters or numbers
#islower()	Checks lowercase
#isupper()	Checks uppercase
#isspace()	Checks whitespace

a = "Shivani"
b = "12345"
c = "Shivani123"

print(a.isalpha())
print(b.isdigit())
print(c.isalnum())
print(a.islower())
print(a.isupper())

#Other useful string operations
#Function	Meaning
#len()	Returns string length
#replace()	Replaces characters or words
#center()	Centers the string
#ljust()	Left-aligns the string
#rjust()	Right-aligns the string
#zfill()	Adds zeros to the beginning

name = "Python"

print(len(name))
print(name.center(20, "*"))
print(name.ljust(10, "-"))
print(name.rjust(10, "-"))
print(name.zfill(10))