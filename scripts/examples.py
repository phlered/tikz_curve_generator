#!/usr/bin/env python3
"""
Exemples d'utilisation du générateur de courbes
"""
from courbe_generator import CurveGenerator


def exemple1_base():
    """Exemple basique avec quelques points"""
    print("=== Exemple 1: Courbe de base ===")
    gen = CurveGenerator()
    
    gen.add_point(2, -1)     # f(2) = -1
    gen.add_point(3, 5)      # f(3) = 5
    gen.add_derivative(3, 0) # f'(3) = 0 (maximum local)
    gen.add_point(5, 2)      # f(5) = 2
    
    gen.save_to_file("exemple1.tex")
    print()


def exemple2_intersections():
    """Exemple avec intersections avec l'axe x"""
    print("=== Exemple 2: Courbe avec intersections ===")
    gen = CurveGenerator()
    
    gen.add_x_intercept(1)   # f(1) = 0
    gen.add_point(3, 4)      # f(3) = 4
    gen.add_x_intercept(7)   # f(7) = 0
    gen.add_derivative(3, 0) # f'(3) = 0 (sommet)
    
    gen.save_to_file("exemple2.tex")
    print()


def exemple3_complexe():
    """Exemple plus complexe avec plusieurs extrema"""
    print("=== Exemple 3: Courbe complexe ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)      # f(0) = 0
    gen.add_point(2, 3)      # f(2) = 3
    gen.add_point(4, 1)      # f(4) = 1
    gen.add_point(6, 4)      # f(6) = 4
    gen.add_point(8, 2)      # f(8) = 2
    
    gen.add_derivative(2, 0)  # f'(2) = 0 (maximum local)
    gen.add_derivative(4, 0)  # f'(4) = 0 (minimum local)
    gen.add_derivative(6, 0)  # f'(6) = 0 (maximum local)
    
    gen.save_to_file("exemple3.tex")
    print()


def exemple4_parabole():
    """Exemple d'une parabole"""
    print("=== Exemple 4: Parabole ===")
    gen = CurveGenerator()
    
    gen.add_x_intercept(1)    # f(1) = 0
    gen.add_point(5, 8)       # f(5) = 8
    gen.add_x_intercept(9)    # f(9) = 0
    gen.add_derivative(5, 0)  # f'(5) = 0 (sommet)
    
    gen.save_to_file("exemple4.tex")
    print()


def exemple5_tangente_specifiee():
    """Exemple avec dérivées spécifiques"""
    print("=== Exemple 5: Dérivées spécifiées ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 1)       # f(0) = 1
    gen.add_point(3, 5)       # f(3) = 5
    gen.add_point(5, 3)       # f(5) = 3
    gen.add_point(8, 6)       # f(8) = 6
    
    gen.add_derivative(0, 2)  # f'(0) = 2 (pente montante)
    gen.add_derivative(3, 0)  # f'(3) = 0 (horizontal)
    gen.add_derivative(5, -2) # f'(5) = -2 (pente descendante)
    gen.add_derivative(8, 1)  # f'(8) = 1 (pente montante douce)
    
    gen.save_to_file("exemple5.tex")
    print()


if __name__ == "__main__":
    print("Génération des exemples...\n")
    
    exemple1_base()
    exemple2_intersections()
    exemple3_complexe()
    exemple4_parabole()
    exemple5_tangente_specifiee()
    
    print("\n✓ Tous les exemples ont été générés!")
    print("Pour compiler un fichier: pdflatex exemple1.tex")
    print("Pour compiler tous: for f in exemple*.tex; do pdflatex $f; done")
