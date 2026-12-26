#dictornary are set or collection of keys-value pairs.it is mutable
d={}#empty dictonary.
marks={
    "shivani":100,
    "shubash":78,
    "rohit":89,
    "jarvis":56,
    "shubham":90

}
print(marks,type(marks))
print(marks["shubham"])
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"rohit":90,"renuka":56})
print(marks)


print(marks.get("shivani1"))#prints none
print(marks["shubham1"])# written error