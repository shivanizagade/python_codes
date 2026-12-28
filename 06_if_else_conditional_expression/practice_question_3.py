# a spam comment is defined as a text containing following keywords"make a money", buy now,click me, free,subscribe this write program to detect these comment spams.

p1="make a money"
p2="buy now"
p3="click me"
p4="free"
p5="subscribe this"

message=input("Enter your message:")


if ((p1 in message) or (p2 in message) or( p3 in message) or( p4 in message) or (p5 in message) ):
    print("This message is spam")
else :
    print("The message is not spam")

#"in" word = checks whether the string is there in given statement or not and 'in' word is case sensitive. 