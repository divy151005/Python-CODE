# WAP to check whether a character is uppercase or lowercase alphabet.
char = input("Enter a character: ")
if char.isalpha():
    if char.isupper():
        print(f"The character '{char}' is an uppercase alphabet.")
    elif char.islower():
        print(f"The character '{char}' is a lowercase alphabet.")
else:
    print(f"The character '{char}' is not an alphabet.")