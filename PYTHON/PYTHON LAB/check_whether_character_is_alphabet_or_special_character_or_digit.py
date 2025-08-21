# WAP to input any character and check whether it is alphabet, digit or special character?
char = input("Enter a character: ")
if len(char) != 1:
    print("Please enter a single character.")
else:
    if char.isalpha():
        print(f"The character '{char}' is an Alphabet.")
    elif char.isdigit():
        print(f"The character '{char}' is a Digit.")
    else:
        print(f"The character '{char}' is a Special Character.")