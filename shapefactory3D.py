from shape3D import Circle3D, Square3D, Triangle3D
from shapefactory import ShapeFactory


class ShapeFactory3D(ShapeFactory):
    @staticmethod
    def createShape(shape_type):
        if shape_type == "Circle":
            return Circle3D()
        elif shape_type == "Square":
            return Square3D()
        elif shape_type == "Triangle":
            return Triangle3D()
        else:
            return None