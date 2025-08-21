#WAP to print the calender of a given month and year?
import calendar
year = int(input("Enter the year: "))
month = int(input("Enter the month (1-12): "))
if month < 1 or month > 12:
    print("Invalid month. Please enter a month between 1 and 12.")
else:
    print(calendar.month(year, month))