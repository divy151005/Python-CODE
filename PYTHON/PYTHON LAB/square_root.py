#WAP to find square root?
import math
num = float(input("Enter a number: "))
if num < 0:
    print("Cannot find square root of a negative number")
else:
    square_root = math.sqrt(num)
    print(f"The square root of {num} is {square_root}")