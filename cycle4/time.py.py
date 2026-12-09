
class Time:
    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def __add__(self, other):
        s = self.__second + other.__second
        m = self.__minute + other.__minute + s // 60
        h = self.__hour + other.__hour + m // 60

        s = s % 60
        m = m % 60

        return Time(h, m, s)

    def display(self):
        print(self.__hour, "hours",
              self.__minute, "minutes",
              self.__second, "seconds")

h1 = int(input("Enter hours for first time: "))
m1 = int(input("Enter minutes for first time: "))
s1 = int(input("Enter seconds for first time: "))

h2 = int(input("Enter hours for second time: "))
m2 = int(input("Enter minutes for second time: "))
s2 = int(input("Enter seconds for second time: "))

t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)

t3 = t1 + t2

print("\nSum of two times:")
t3.display()
