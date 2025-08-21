# WAP to calculate the sum of three number if the given number are equal then return 3 times of their sum 
num1=int(input("Enter Number 1: "))
num2=int(input("Enter Number 2: "))
num3=int(input("Enter Number 3: "))
if num1==num2==num3:
    print((num1+num2+num3)*3)
else:
    print(num1+num2+num3)