class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

 
l1 = float(input("Enter length of Rectangle 1: "))
b1 = float(input("Enter breadth of Rectangle 1: "))
r1 = Rectangle(l1, b1)

l2 = float(input("Enter length of Rectangle 2: "))
b2 = float(input("Enter breadth of Rectangle 2: "))
r2 = Rectangle(l2, b2)
 
print(f"Rectangle 1 -> Area: {r1.area()}, Perimeter: {r1.perimeter()}")
print(f"Rectangle 2 -> Area: {r2.area()}, Perimeter: {r2.perimeter()}")
if r1.area() > r2.area():
    print("Rectangle 2 has a smaller area than Rectangle 1.")
else:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
