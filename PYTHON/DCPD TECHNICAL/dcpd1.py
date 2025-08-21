"""# Question1. WAP to find simple interest in which p,r,t in taken from user and printed with the statement
p=int(input("Enter the principal: "))
r=int(input("Enter the rate: "))
t=int(input("Enter the time: "))
si=(p*r*t)//100
print(f"Simple interest of {p},{r},{t} is {si}")"""


# Question2. WAP which enter the user details name,section,roll no. is first print statement print name and in other print statment section but the output of above two statement display in a single line separate by space @ space in next print statement print roll no. and it datatype separate by space ,space but the roll no. should in integer type
name=input("Enter your name: ")
section=input("Enter section: ")
roll_no=int(input("Enter roll no.: "))
print(name,end=" @ ")
print(section)
print(roll_no,type(roll_no),sep=",")
