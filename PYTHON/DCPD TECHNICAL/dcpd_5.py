'''
# Program to find the maximum number from a list

# Initialize an empty list to store numbers
numbers = []

# Prompt the user to enter the number of elements
n = int(input("Enter the number of elements: "))

# Collect numbers from the user
for i in range(n):
    num = int(input(f"Enter value {i + 1}: "))
    numbers.append(num)

# Initialize max_number with the first element of the list
max_number = numbers[0]

# Iterate through the list to find the maximum number
for number in numbers:
    if number > max_number:
        max_number = number

# Print the maximum number
print("The maximum number is:", max_number)
'''
age=9
name="CD"
print("my name is", name ,"age is", age)
#wap to count the len of string with built in function#zz