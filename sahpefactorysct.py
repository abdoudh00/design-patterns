from shape import Circle, Square, Triangle


class ShapeFactorySCT:
    @staticmethod
    def createShape(shape_type):
        if shape_type == "Circle":
            return Circle()
        elif shape_type == "Square":
            return Square()
        elif shape_type == "Triangle":
            return Triangle()
        else:
            print(f"Shape {shape_type} not supported by this factory")
            return None