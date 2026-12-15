import math
class Point:
    def __init__(self, x=0.0, y=0.0):
        # Private coordinates
        self.__x = x
        self.__y = y
    def getx(self):
        # Return the x coordinate
        return self.__x
    def gety(self):
        # Return the y coordinate
        return self.__y
    def distance_from_xy(self, x, y):
        # Distance between this point and the point (x, y)
        return math.hypot(self.__x - x, self.__y - y)
    def distance_from_point(self, point):
        # Distance between this point and another Point object
        return self.distance_from_xy(point.getx(), point.gety())
point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))
