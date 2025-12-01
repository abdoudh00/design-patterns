from comptefactory import ConcreteCompteFactory
from sahpefactorysct import ShapeFactorySCT
from shapeFactory2D import ShapeFactory2D
from shapefactory import ShapeFactory
from shapefactory3D import ShapeFactory3D
from shapefactoryscr import ShapeFactorySCR

if __name__ == "__main__":

    for shape_type in ("Circle", "Square", "Triangle", "Rectangle"):
        shape = ShapeFactory.createShape(shape_type)
        if shape:
            shape.draw()
            shape.erase()

    print("SCT Factory:")
    sct_factory = ShapeFactorySCT()
    for shape_type in ("Circle", "Square", "Triangle"):
        shape = sct_factory.createShape(shape_type)
        if shape:
            shape.draw()

    print("SCR Factory:")
    scr_factory = ShapeFactorySCR()
    for shape_type in ("Circle", "Square", "Rectangle"):
        shape = scr_factory.createShape(shape_type)
        if shape:
            shape.draw()

    print("\ngestion de stock:")
    compte_factory = ConcreteCompteFactory()
    types_comptes = ["Gestionnaire", "Vendeur", "Visiteur"]

    for type_compte in types_comptes:
        print(f"\n--- Compte {type_compte} ---")
        compte = compte_factory.createCompte(type_compte)
        if compte:
            compte.stock()
            compte.achat()
            compte.commande()
            if hasattr(compte, 'voir_revenus'):
                compte.voir_revenus()

    print("Creating 2D shapes:")
    factory_2d = ShapeFactory2D()
    for shape_type in ("Circle", "Square", "Triangle"):
        shape = factory_2d.createShape(shape_type)
        if shape:
            shape.draw()
            shape.erase()

    print("\nCreating 3D shapes:")
    factory_3d = ShapeFactory3D()
    for shape_type in ("Circle", "Square", "Triangle"):
        shape = factory_3d.createShape(shape_type)
        if shape:
            shape.draw()
            shape.erase()