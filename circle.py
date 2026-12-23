pi = 3.14

Q = input("Do you want to calculate any operation? for circle or rectangle: ")

if Q == "circle":
    question = input("Do you want to calculate the area or perimeter of a circle? (area/perimeter): ")
    if question == "area":
        Area = int(input("Enter the radius of the circle: "))
        area = pi * Area * Area
        print(f"The area of the circle is: {area}")
    elif question == "perimeter":
        Perimeter = int(input("Enter the radius of the circle: "))
        perimeter = 2 * pi * Perimeter
        print(f"The perimeter of the circle is: {perimeter}")

else:
    Question = input("Do you want to calculate the area or perimeter of a rectangle? (area/perimeter): ")
    if Question == "area":
        Length = int(input("Enter the length of the rectangle: "))
        Width = int(input("Enter the width of the rectangle: "))
        area = Length * Width
        print(f"The area of the rectangle is: {area}")
    elif Question == "perimeter":
        Length = int(input("Enter the length of the rectangle: "))
        Width = int(input("Enter the width of the rectangle: "))
        perimeter = 2 * (Length + Width)
        print(f"The perimeter of the rectangle is: {perimeter}")

