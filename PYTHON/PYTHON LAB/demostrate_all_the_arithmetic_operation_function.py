'''
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
def exp(a,b):
    return a**b
print("Addition:",add(10,20))
print("Subtraction:",sub(10,20))
print("Multiplication:",mul(10,20))
print("Division:",div(10,20))
print("Modulus:",mod(10,20))
print("Exponentiation:",exp(10,20))

# WAP to demonstrate reccursion
def add(a,b):
    def printing():
        print("Addition:",a+b)
    printing()
    return a+b
a=10
b=20
add(a,b)
'''
# Example using break, continue, and pass

for i in range(1, 10):
    if i == 3:
        continue  # Skip the rest of the loop when i is 3

    if i == 6:
        pass  # Does nothing, acts as a placeholder

    if i == 8:
        break  # Exit the loop completely

    print(i)