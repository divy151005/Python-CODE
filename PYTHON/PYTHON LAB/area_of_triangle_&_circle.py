#WAP to calculate area and perimeter of triangle and circle?
import math
print("Type t for triangle")
print("Type c for circle")
choice = input("Enter your choice: ")
if choice == "t":
        a = float(input("Enter side a of the triangle: "))
        b = float(input("Enter side b of the triangle: "))
        c = float(input("Enter side c of the triangle: "))
        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        perimeter = a + b + c
        print(f"Triangle area: {area:.2f}")
        print(f"Triangle perimeter: {perimeter:.2f}")
elif choice == "c":
        radius = float(input("Enter the radius of the circle: "))
        area = math.pi * (radius ** 2)
        perimeter = 2 * math.pi * radius
        print(f"Circle area: {area:.2f}")
        print(f"Circle perimeter: {perimeter:.2f}")
else:
        print("Invalid choice. Please try again.")