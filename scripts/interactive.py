#!/usr/bin/env python3
"""
Script interactif pour créer des courbes
"""
from courbe_generator import CurveGenerator


def main():
    print("=" * 60)
    print("  GÉNÉRATEUR DE COURBES TIKZ")
    print("=" * 60)
    print()
    
    gen = CurveGenerator()
    
    print("Ajoutez des contraintes pour votre courbe.")
    print("Les points seront automatiquement triés par ordre croissant de x.\n")
    
    # Saisie des points
    print("--- POINTS (f(x) = y) ---")
    while True:
        reponse = input("Ajouter un point ? (o/n) : ").lower()
        if reponse != 'o':
            break
        
        try:
            x = float(input("  x = "))
            y = float(input("  y = "))
            gen.add_point(x, y)
            print(f"  ✓ Point ajouté : f({x}) = {y}\n")
        except ValueError:
            print("  ✗ Valeur invalide, réessayez.\n")
    
    # Saisie des intersections avec x
    print("\n--- INTERSECTIONS AVEC L'AXE X (f(x) = 0) ---")
    while True:
        reponse = input("Ajouter une intersection ? (o/n) : ").lower()
        if reponse != 'o':
            break
        
        try:
            x = float(input("  x = "))
            gen.add_x_intercept(x)
            print(f"  ✓ Intersection ajoutée : f({x}) = 0\n")
        except ValueError:
            print("  ✗ Valeur invalide, réessayez.\n")
    
    # Saisie des dérivées
    print("\n--- DÉRIVÉES (f'(x) = pente) ---")
    print("Exemples : f'(x) = 0 pour un extremum")
    print("          f'(x) = 2 pour une pente montante")
    print("          f'(x) = -1 pour une pente descendante\n")
    
    while True:
        reponse = input("Ajouter une contrainte de dérivée ? (o/n) : ").lower()
        if reponse != 'o':
            break
        
        try:
            x = float(input("  x = "))
            slope = float(input("  pente = "))
            gen.add_derivative(x, slope)
            print(f"  ✓ Dérivée ajoutée : f'({x}) = {slope}\n")
        except ValueError:
            print("  ✗ Valeur invalide, réessayez.\n")
    
    # Vérification
    if len(gen.point_constraints) < 2:
        print("\n✗ Erreur : Au moins 2 points sont nécessaires pour tracer une courbe.")
        return
    
    # Nom du fichier
    print("\n--- GÉNÉRATION ---")
    filename = input("Nom du fichier (défaut: courbe.tex) : ").strip()
    if not filename:
        filename = "courbe.tex"
    if not filename.endswith('.tex'):
        filename += '.tex'
    
    # Options
    print("\nOptions :")
    grid = input("  Afficher la grille ? (o/n, défaut: o) : ").lower() != 'n'
    points = input("  Afficher les points ? (o/n, défaut: o) : ").lower() != 'n'
    
    # Génération
    try:
        gen.save_to_file(filename, standalone=True)
        print(f"\n✓ Succès ! Fichier créé : {filename}")
        print(f"\nPour compiler :")
        print(f"  pdflatex {filename}")
        print(f"\nOu pour visualiser directement :")
        print(f"  pdflatex {filename} && open {filename.replace('.tex', '.pdf')}")
    except Exception as e:
        print(f"\n✗ Erreur lors de la génération : {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterruption par l'utilisateur.")
