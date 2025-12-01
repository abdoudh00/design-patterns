from shape import Circle, Square, Rectangle


class ShapeFactorySCR:
    @staticmethod
    def createShape(shape_type):
        if shape_type == "Circle":
            return Circle()
        elif shape_type == "Square":
            return Square()
        elif shape_type == "Rectangle":
            return Rectangle()
        else:
            print(f"Shape {shape_type} not supported by this factory")
            return None