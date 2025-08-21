# WAP to input week number and print week day?
# Define a dictionary to map week numbers to week days
week_days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

week_number = int(input("Enter a week number (1-7): "))
if week_number < 1 or week_number > 7:
    print("Invalid week number. Please enter a number between 1 and 7.")
else:
    print(week_days[week_number])