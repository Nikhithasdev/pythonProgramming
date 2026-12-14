class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


length1 = float(input("Enter length of Rectangle 1: "))
breadth1 = float(input("Enter breadth of Rectangle 1: "))
rectangle1 = Rectangle(length1, breadth1)

length2 = float(input("Enter length of Rectangle 2: "))
breadth2 = float(input("Enter breadth of Rectangle 2: "))
rectangle2 = Rectangle(length2, breadth2)

print(f"Rectangle 1 -> Area: {rectangle1.area()}, Perimeter: {rectangle1.perimeter()}")
print(f"Rectangle 2 -> Area: {rectangle2.area()}, Perimeter: {rectangle2.perimeter()}")

if rectangle1.area() > rectangle2.area():
    print("Rectangle 1 has a larger area than Rectangle 2.")
elif rectangle1.area() < rectangle2.area():
    print("Rectangle 2 has a larger area than Rectangle 1.")
else:
    print("Both rectangles have the same area.")
