# WAP to calculate of the factorial of given number
num=int(input("Enter Number: "))
num1= num
fact=1
for i in range(num):
    fact=fact*num
    num-=1
print(f"the factorial of {num1} is {fact}")