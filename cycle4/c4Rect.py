class Rectangle:

    def __init__(self, length, width):

        self.__length = length
        self.__width = width

    def area(self):

        return self.__length * self.__width

    def __lt__(self, other):

            return self.area() < other.area()


rect1 = Rectangle(4, 5)
rect2 = Rectangle(6, 7)
print("Rectangle of r1:",rect1.area())
print("Rectangle of r2:",rect2.area())
if rect1 < rect2:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
else:
    print("Rectangle 1 does not have a smaller area than Rectangle 2.")
