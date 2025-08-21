# WAP to print Fibonacci series up to n terms.
num=int(input("Enter a number: "))
n1=0
n2=1
print(n1)
print(n2)
for i in range(2,num):
    n3=n1+n2
    print(n3)
    n1=n2
    n2=n3
    print("Fibonacci series up to",num,"terms:")