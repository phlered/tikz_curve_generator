#!/usr/bin/env python3
"""
Exemples démontrant toutes les nouvelles fonctionnalités
"""
from courbe_generator import CurveGenerator


def exemple_nouvelle_apparence():
    """Exemple avec nouvelle apparence : courbe noire, tangentes rouges"""
    print("=== Exemple 1: Nouvelle apparence ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)
    gen.add_point(2, 4)
    gen.add_point(4, 2)
    gen.add_point(6, 5)
    
    gen.add_derivative(0, 1)
    gen.add_derivative(2, 0)
    gen.add_derivative(4, 1)
    gen.add_derivative(6, 0)
    
    # Courbe noire, tangentes rouges prolongées
    gen.save_to_file("nouvelle_apparence.tex", show_tangents=True)
    print("✓ Fichier créé: nouvelle_apparence.tex")
    print("  - Courbe en noir")
    print("  - Tangentes en rouge, prolongées jusqu'aux bords")
    print("  - Pas de coordonnées sur les points\n")


def exemple_affichage_selectif():
    """Exemple d'affichage sélectif de points et tangentes"""
    print("=== Exemple 2: Affichage sélectif ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 1)    # Point 0
    gen.add_point(2, 3)    # Point 1
    gen.add_point(4, 2)    # Point 2
    gen.add_point(6, 4)    # Point 3
    
    gen.add_derivative(0, 1)    # Tangente 0
    gen.add_derivative(2, 0)    # Tangente 1
    gen.add_derivative(4, 0)    # Tangente 2
    gen.add_derivative(6, 1)    # Tangente 3
    
    # Afficher seulement certains points et tangentes
    tikz = gen.generate_tikz(
        show_points=True,
        points_to_show=[1, 2],  # Seulement les points 1 et 2
        show_tangents=True,
        tangents_to_show=[0, 2, 3]  # Tangentes 0, 2 et 3 (pas la 1)
    )
    
    # Sauvegarder dans un fichier standalone
    with open("affichage_selectif.tex", "w") as f:
        f.write(f"""\\documentclass{{standalone}}
\\usepackage{{pgfplots}}
\\pgfplotsset{{compat=1.18}}

\\begin{{document}}
{tikz}
\\end{{document}}
""")
    
    print("✓ Fichier créé: affichage_selectif.tex")
    print("  - Points affichés : 1 et 2 (pas 0 et 3)")
    print("  - Tangentes affichées : 0, 2 et 3 (pas 1)\n")


def exemple_grille_personnalisee():
    """Exemple avec grille personnalisée"""
    print("=== Exemple 3: Grille personnalisée ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)
    gen.add_point(5, 10)
    gen.add_point(10, 15)
    
    gen.add_derivative(5, 3)
    
    # Grille avec pas personnalisés
    tikz = gen.generate_tikz(
        xmin=0, xmax=10,
        ymin=0, ymax=16,
        grid_step_x=2,    # Grille tous les 2 en X
        grid_step_y=0.5,  # Grille tous les 0.5 en Y
        show_tangents=True
    )
    
    with open("grille_personnalisee.tex", "w") as f:
        f.write(f"""\\documentclass{{standalone}}
\\usepackage{{pgfplots}}
\\pgfplotsset{{compat=1.18}}

\\begin{{document}}
{tikz}
\\end{{document}}
""")
    
    print("✓ Fichier créé: grille_personnalisee.tex")
    print("  - Limites : x=[0,10], y=[0,16]")
    print("  - Grille X : tous les 2")
    print("  - Grille Y : tous les 0.5\n")


def exemple_tangentes_prolongees():
    """Exemple montrant bien les tangentes prolongées"""
    print("=== Exemple 4: Tangentes prolongées ===")
    gen = CurveGenerator()
    
    # Fonction avec différentes pentes
    gen.add_point(0, 2)
    gen.add_point(3, 5)
    gen.add_point(6, 3)
    gen.add_point(9, 6)
    
    gen.add_derivative(0, 0.5)   # Pente douce
    gen.add_derivative(3, 0)     # Horizontale
    gen.add_derivative(6, 2)     # Pente forte
    gen.add_derivative(9, -0.5)  # Pente négative douce
    
    gen.save_to_file("tangentes_prolongees.tex", show_tangents=True)
    print("✓ Fichier créé: tangentes_prolongees.tex")
    print("  - Tangentes prolongées d'un bord à l'autre")
    print("  - Différentes pentes pour voir l'effet\n")


def exemple_sans_preambule():
    """Exemple de sortie sans préambule LaTeX (pour intégration)"""
    print("=== Exemple 5: Sans préambule (pour intégration) ===")
    gen = CurveGenerator()
    
    gen.add_point(1, 1)
    gen.add_point(3, 4)
    gen.add_point(5, 2)
    gen.add_derivative(3, 0)
    
    tikz = gen.generate_tikz(show_tangents=True)
    
    # Sauvegarder juste le code TikZ
    with open("sans_preambule.tex", "w") as f:
        f.write(tikz)
    
    print("✓ Fichier créé: sans_preambule.tex")
    print("  - Code TikZ pur, sans préambule")
    print("  - Prêt à intégrer dans un document existant")
    print("  - Utiliser avec \\input{sans_preambule.tex}\n")


def exemple_avec_preambule():
    """Exemple de sortie avec préambule LaTeX (standalone)"""
    print("=== Exemple 6: Avec préambule (standalone) ===")
    gen = CurveGenerator()
    
    gen.add_point(1, 1)
    gen.add_point(3, 4)
    gen.add_point(5, 2)
    gen.add_derivative(3, 0)
    
    gen.save_to_file("avec_preambule.tex", standalone=True, show_tangents=True)
    print("✓ Fichier créé: avec_preambule.tex")
    print("  - Document complet avec préambule")
    print("  - Compile directement avec pdflatex\n")


def exemple_comparaison():
    """Créer deux versions pour comparaison"""
    print("=== Exemple 7: Comparaison avec/sans options ===")
    gen = CurveGenerator()
    
    gen.add_point(0, 0)
    gen.add_point(2, 4)
    gen.add_point(4, 1)
    gen.add_point(6, 3)
    
    gen.add_derivative(0, 2)
    gen.add_derivative(2, 0)
    gen.add_derivative(4, 0)
    gen.add_derivative(6, 1)
    
    # Version avec tout affiché
    gen.save_to_file("comparaison_complete.tex", 
                     show_tangents=True, show_points=True)
    
    # Version minimaliste (juste la courbe)
    tikz_mini = gen.generate_tikz(
        show_points=False,
        show_tangents=False
    )
    with open("comparaison_minimaliste.tex", "w") as f:
        f.write(f"""\\documentclass{{standalone}}
\\usepackage{{pgfplots}}
\\pgfplotsset{{compat=1.18}}

\\begin{{document}}
{tikz_mini}
\\end{{document}}
""")
    
    print("✓ Fichiers créés:")
    print("  - comparaison_complete.tex (avec tangentes)")
    print("  - comparaison_minimaliste.tex (juste la courbe)\n")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("  DÉMONSTRATION DES NOUVELLES FONCTIONNALITÉS")
    print("="*60 + "\n")
    
    exemple_nouvelle_apparence()
    exemple_affichage_selectif()
    exemple_grille_personnalisee()
    exemple_tangentes_prolongees()
    exemple_sans_preambule()
    exemple_avec_preambule()
    exemple_comparaison()
    
    print("="*60)
    print("  ✓ Tous les exemples ont été générés!")
    print("="*60)
    print("\nCaractéristiques des nouveaux fichiers :")
    print("  - Courbe en NOIR (black, very thick)")
    print("  - Tangentes en ROUGE (red, thick, dashed)")
    print("  - Tangentes prolongées jusqu'aux bords")
    print("  - Pas de coordonnées sur les points")
    print("  - Grilles personnalisables")
    print("  - Affichage sélectif points/tangentes")
    print("\nPour compiler un fichier :")
    print("  pdflatex nouvelle_apparence.tex")
    print("  open nouvelle_apparence.pdf")
    print("\nPour compiler tous :")
    print("  for f in nouvelle_*.tex tangentes_*.tex grille_*.tex; do")
    print("    pdflatex $f 2>&1 | grep -q 'Error' || echo \"✓ $f compilé\"")
    print("  done")
    print("\nInterface web :")
    print("  open web/index.html")
    print("  - Cases à cocher pour afficher/masquer individuellement")
    print("  - Paramètres xmin, xmax, ymin, ymax")
    print("  - Pas de grille X et Y personnalisables")
    print("  - Option 'Inclure le préambule LaTeX'")
    print("  - Valeurs x et y affichées sur les axes")
