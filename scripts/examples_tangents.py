#!/usr/bin/env python3
"""
Exemples démontrant l'affichage des tangentes
"""
from courbe_generator import CurveGenerator


def exemple_tangentes_horizontales():
    """Exemple avec tangentes horizontales (extrema)"""
    print("=== Exemple 1: Tangentes horizontales (extrema) ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 1)
    gen.add_point(2, 5)    # Maximum
    gen.add_point(4, 2)    # Minimum
    gen.add_point(6, 4)
    
    gen.add_derivative(2, 0)   # Tangente horizontale au max
    gen.add_derivative(4, 0)   # Tangente horizontale au min
    
    gen.save_to_file("tangentes_horizontales.tex", show_tangents=True)
    print("✓ Fichier créé: tangentes_horizontales.tex\n")


def exemple_tangentes_variees():
    """Exemple avec différentes pentes de tangentes"""
    print("=== Exemple 2: Tangentes avec différentes pentes ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)
    gen.add_point(2, 2)
    gen.add_point(4, 3)
    gen.add_point(6, 3.5)
    
    gen.add_derivative(0, 3)    # Pente forte (montée rapide)
    gen.add_derivative(2, 1)    # Pente moyenne
    gen.add_derivative(4, 0.5)  # Pente douce
    gen.add_derivative(6, 0.1)  # Quasi-horizontal (plateau)
    
    gen.save_to_file("tangentes_variees.tex", show_tangents=True)
    print("✓ Fichier créé: tangentes_variees.tex\n")


def exemple_tangentes_negatives():
    """Exemple avec tangentes négatives (descente)"""
    print("=== Exemple 3: Tangentes négatives ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 5)
    gen.add_point(2, 4)
    gen.add_point(4, 1)
    gen.add_point(6, 0)
    
    gen.add_derivative(0, -0.5)  # Descente douce
    gen.add_derivative(2, -1.5)  # Descente rapide
    gen.add_derivative(4, -1)    # Descente moyenne
    gen.add_derivative(6, -0.2)  # Fin de descente
    
    gen.save_to_file("tangentes_negatives.tex", show_tangents=True)
    print("✓ Fichier créé: tangentes_negatives.tex\n")


def exemple_comparaison():
    """Exemple montrant avec et sans tangentes"""
    print("=== Exemple 4: Comparaison avec/sans tangentes ===")
    
    # Créer la courbe de base
    gen = CurveGenerator()
    gen.add_point(1, 1)
    gen.add_point(3, 4)
    gen.add_point(5, 2)
    gen.add_derivative(3, 0)
    
    # Version avec tangentes
    gen.save_to_file("comparaison_avec_tangentes.tex", show_tangents=True)
    print("✓ Fichier créé: comparaison_avec_tangentes.tex")
    
    # Version sans tangentes
    gen.save_to_file("comparaison_sans_tangentes.tex", show_tangents=False)
    print("✓ Fichier créé: comparaison_sans_tangentes.tex\n")


def exemple_parabole_tangentes():
    """Parabole avec tangentes au sommet et aux racines"""
    print("=== Exemple 5: Parabole avec tangentes ===")
    gen = CurveGenerator()
    
    gen.add_x_intercept(0)     # Racine
    gen.add_point(3, 6)        # Sommet
    gen.add_x_intercept(6)     # Racine
    
    gen.add_derivative(0, 2)   # Tangente montante à la racine gauche
    gen.add_derivative(3, 0)   # Tangente horizontale au sommet
    gen.add_derivative(6, -2)  # Tangente descendante à la racine droite
    
    gen.save_to_file("parabole_tangentes.tex", show_tangents=True)
    print("✓ Fichier créé: parabole_tangentes.tex\n")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("  DÉMONSTRATION DES TANGENTES")
    print("="*60 + "\n")
    
    exemple_tangentes_horizontales()
    exemple_tangentes_variees()
    exemple_tangentes_negatives()
    exemple_comparaison()
    exemple_parabole_tangentes()
    
    print("="*60)
    print("  ✓ Tous les exemples ont été générés!")
    print("="*60)
    print("\nPour compiler un fichier:")
    print("  pdflatex tangentes_horizontales.tex")
    print("  open tangentes_horizontales.pdf")
    print("\nPour compiler tous les fichiers:")
    print("  for f in tangentes_*.tex parabole_tangentes.tex comparaison_*.tex; do")
    print("    pdflatex $f")
    print("  done")
    print("\nLes tangentes sont affichées en vert avec des pointillés.")
    print("Pour désactiver l'affichage des tangentes, utilisez:")
    print("  gen.save_to_file('fichier.tex', show_tangents=False)")
