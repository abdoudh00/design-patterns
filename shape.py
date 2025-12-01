#!/usr/bin/env python
# -*- coding: utf-8 -*-

class Shape:
    def draw(self): pass
    def erase(self): pass

class Circle(Shape):
    def draw(self): print("Circle.draw")
    def erase(self): print("Circle.erase")

class Square(Shape):
    def draw(self): print("Square.draw")
    def erase(self): print("Square.erase")

class Triangle(Shape):
    def draw(self): print("Triangle.draw")
    def erase(self): print("Triangle.erase")

class Rectangle(Shape):
    def draw(self): print("Rectangle.draw")
    def erase(self): print("Rectangle.erase")

if __name__ == "__main__":
    import sys
    for shape_type in ("Circle", "Square", "Triangle", "Rectangle"):
        if shape_type == "Circle":
            shape = Circle()
        elif shape_type == "Square":
            shape = Square()
        elif shape_type == "Triangle":
            shape = Triangle()
        elif shape_type == "Rectangle":
            shape = Rectangle()
        else:
            print("Bad shape creation: " + shape_type)
            sys.exit()
        shape.draw()
        shape.erase()