#!/usr/bin/env python3
"""
Exemples avancés avec le générateur de courbes
"""
from courbe_generator import CurveGenerator


def fonction_sinus_approx():
    """Approximation d'une fonction sinusoïdale"""
    print("=== Approximation sinusoïdale ===")
    gen = CurveGenerator()
    
    # Points clés d'un sinus sur [0, 2π]
    import math
    gen.add_point(0, 0)
    gen.add_point(math.pi/2, 1)
    gen.add_point(math.pi, 0)
    gen.add_point(3*math.pi/2, -1)
    gen.add_point(2*math.pi, 0)
    
    # Dérivées (cosinus)
    gen.add_derivative(0, 1)           # cos(0) = 1
    gen.add_derivative(math.pi/2, 0)   # cos(π/2) = 0
    gen.add_derivative(math.pi, -1)    # cos(π) = -1
    gen.add_derivative(3*math.pi/2, 0) # cos(3π/2) = 0
    gen.add_derivative(2*math.pi, 1)   # cos(2π) = 1
    
    gen.save_to_file("avance_sinus.tex")
    print()


def fonction_polynomiale():
    """Fonction polynomiale avec plusieurs extrema"""
    print("=== Polynôme avec extrema ===")
    gen = CurveGenerator()
    
    # Polynomial-like behavior
    gen.add_point(0, 0)
    gen.add_point(1, 2)
    gen.add_point(2, 1)
    gen.add_point(3, 3)
    gen.add_point(4, 2)
    gen.add_point(5, 4)
    
    gen.add_derivative(1, 0)   # Maximum local
    gen.add_derivative(2, 0)   # Minimum local
    gen.add_derivative(3, 0)   # Maximum local
    gen.add_derivative(4, 0)   # Minimum local
    
    gen.save_to_file("avance_polynome.tex")
    print()


def courbe_croissance():
    """Courbe de croissance logistique"""
    print("=== Courbe de croissance ===")
    gen = CurveGenerator()
    
    # Croissance lente, puis rapide, puis plateau
    gen.add_point(0, 1)
    gen.add_point(2, 2)
    gen.add_point(4, 5)
    gen.add_point(6, 8)
    gen.add_point(8, 9.5)
    gen.add_point(10, 9.9)
    
    gen.add_derivative(0, 0.5)   # Démarrage lent
    gen.add_derivative(4, 2)     # Croissance rapide
    gen.add_derivative(10, 0.1)  # Plateau
    
    gen.save_to_file("avance_croissance.tex")
    print()


def courbe_descente_montee():
    """Courbe en U (descente puis montée)"""
    print("=== Courbe en U ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 5)
    gen.add_point(2, 3)
    gen.add_point(4, 1)
    gen.add_point(6, 3)
    gen.add_point(8, 5)
    
    gen.add_derivative(0, -1)   # Descente
    gen.add_derivative(4, 0)    # Minimum
    gen.add_derivative(8, 1)    # Montée
    
    gen.save_to_file("avance_u.tex")
    print()


def courbe_avec_tangente_verticale_approx():
    """Courbe avec changement de pente brutal"""
    print("=== Changement de pente brutal ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)
    gen.add_point(2, 1)
    gen.add_point(2.5, 5)  # Point proche pour forcer une montée rapide
    gen.add_point(3, 8)
    gen.add_point(5, 9)
    
    gen.add_derivative(0, 0.2)   # Pente douce
    gen.add_derivative(2.5, 10)  # Pente très forte
    gen.add_derivative(5, 0.1)   # Retour à la douceur
    
    gen.save_to_file("avance_brutal.tex")
    print()


def fonction_rationnelle_approx():
    """Approximation d'une fonction rationnelle avec asymptote"""
    print("=== Approximation de fonction rationnelle ===")
    gen = CurveGenerator()
    
    # Simule 1/(x-3) pour x < 3
    gen.add_point(0, 0.33)
    gen.add_point(1, 0.5)
    gen.add_point(2, 1)
    gen.add_point(2.5, 2)
    gen.add_point(2.8, 5)
    
    gen.add_derivative(0, -0.1)
    gen.add_derivative(2.8, 25)  # Pente très forte près de l'asymptote
    
    gen.save_to_file("avance_rationnelle.tex")
    print()


if __name__ == "__main__":
    print("Génération des exemples avancés...\n")
    
    fonction_sinus_approx()
    fonction_polynomiale()
    courbe_croissance()
    courbe_descente_montee()
    courbe_avec_tangente_verticale_approx()
    fonction_rationnelle_approx()
    
    print("\n✓ Tous les exemples avancés ont été générés!")
    print("Pour compiler: make compile")
