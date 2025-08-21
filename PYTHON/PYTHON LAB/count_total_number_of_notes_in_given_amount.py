# WAP to count total number of notes in given amount
denominations = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
amount = int(input("Enter the amount: "))
notes_count = {}
for denomination in denominations:
    count = amount // denomination
    amount %= denomination
    if count > 0:
        notes_count[denomination] = count
print("Total number of notes:")
for denomination, count in notes_count.items():
    print(f"{denomination}: {count}")
total_notes = sum(notes_count.values())
print(f"Total notes: {total_notes}")