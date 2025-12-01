from shape2D import Circle2D, Square2D, Triangle2D
from shapefactory import ShapeFactory


class ShapeFactory2D(ShapeFactory):
    @staticmethod
    def createShape(shape_type):
        if shape_type == "Circle":
            return Circle2D()
        elif shape_type == "Square":
            return Square2D()
        elif shape_type == "Triangle":
            return Triangle2D()
        else:
            return None