from shape import Square, Circle, Rectangle, Triangle


class Circle2D(Circle):
    def draw(self): print("Circle2D.draw2D ")
    def erase(self): print("Circle2D.erase2D")

class Square2D(Square):
    def draw(self): print("Square2D.draw2D ")
    def erase(self): print("Square2D.erase2D")

class Rectangle2D(Rectangle):
    def draw(self): print("Rectangle2D.draw2D ")
    def erase(self): print("Rectangle2D.erase2D ")

class Triangle2D(Triangle):
    def draw(self): print("Triangle2D.draw2D ")
    def erase(self):print("Triangle2D.erase2D")