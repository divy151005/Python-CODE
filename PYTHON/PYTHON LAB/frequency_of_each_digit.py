# WAP to find frequency of each digit in a given integer.
num = input("Enter a number: ")
f = {}
for i in num:
    f[i] = f.get(i, 0) + 1
print("Frequency of each digit:", f)
