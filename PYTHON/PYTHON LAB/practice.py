# WAP to sum of all odd number of 1 to n.
"""
num = int(input("Enter a number: "))
sum = 0
for i in range(1, num+1):
    if i % 2 != 0:
      sum += i
print("Sum of odd numbers between 1 and", num, "is:",sum)
"""
# WAP to calculate factorial of a number.
"""
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num+1):
   fact *= i
print("Factorial of", num, "is:", fact)
"""
# WAP to print maximum of three number.
"""
num1=int(input("Enter 1st Number: "))
num2=int(input("Enter 2nd Number: "))
num3=int(input("Enter 3rd Number: "))
if num1!=num2!=num3:
    if num1>num2 and num1>num3:
        print(f"{num1} is greater than {num2} and {num3}")
    elif num2>num1 and num2>num3:
        print(f"{num2} is greater than {num1} and{num3}")
    else:
        print(f"{num3} is greater than {num1} and {num2}")
else:
    print("All number are equal")
"""
# WAP to check given number is odd or even.
"""
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is even number")
else:
    print(f"{num} is odd number")
"""