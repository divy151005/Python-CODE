# WAP to find first and last digit of a number.
num = int(input("Enter a number: "))
str_num = str(num)
first_digit = int(str_num[0])
last_digit = num % 10
print("First digit:", first_digit)
print("Last digit:", last_digit)