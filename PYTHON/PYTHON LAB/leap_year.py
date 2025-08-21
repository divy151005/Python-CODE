#WAP to find whether a given year is leap or not
year=int(input("Enter Year: "))
if year>=1000 and year<=9999:
    if year%4==0:
        print(f"{year} was a leap year")
    else:
        print(f"{year} was not leap year")
else:
    print("Invalid year")