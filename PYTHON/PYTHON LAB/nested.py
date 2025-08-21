# WAP to find greatest among three members uisng nested if-else?
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))


if num1 >= num2:
    if num1 >= num3:
        greatest = num1
    else:
        greatest = num3  
else:
    if num2 >= num3:
        greatest = num2  
    else:
        greatest = num3 


print("The greatest number among", num1, ",", num2,",",num3, "is:", greatest)


