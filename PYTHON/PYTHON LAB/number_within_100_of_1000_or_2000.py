# WAP to test whether a number is within 100 of 1000 or 2000 ?
num = int(input("Enter Number: "))
if num>=100 and num<=1000:
    print("Number is between 100 to 1000")
elif num<1000 and num>=2000:
    print("Number is between 1000 to 2000")
else:
    print("Number is not whether in between 100 of 1000 or 2000 ")