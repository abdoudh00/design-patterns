from shape import Circle, Square, Triangle


class Circle3D(Circle):
    def draw(self): print("Circle3D.draw3D ")
    def erase(self): print("Circle3D.erase3D ")

class Square3D(Square):
    def draw(self): print("Square3D.draw3D")
    def erase(self): print("Square3D.erase3D")

class Triangle3D(Triangle):
    def draw(self): print("Triangle3D.draw3D ")
    def erase(self):print("Triangle3D.erase3D ")

