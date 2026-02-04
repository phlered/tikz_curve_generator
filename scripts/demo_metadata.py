#!/usr/bin/env python3
"""
Démonstration de la fonctionnalité de métadonnées
Génère plusieurs courbes et montre comment extraire leurs métadonnées
"""

import sys
import os

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from courbe_generator import CurveGenerator

print("=" * 70)
print("🎨 DÉMONSTRATION : MÉTADONNÉES DANS LES FICHIERS TIKZ")
print("=" * 70)
print()

# Créer le dossier de sortie
output_dir = "demo_metadata"
os.makedirs(output_dir, exist_ok=True)

# Exemple 1 : Courbe simple avec maximum
print("📊 Génération 1 : Courbe avec maximum local")
print("-" * 70)
gen1 = CurveGenerator()
gen1.add_point(0, 1)
gen1.add_point(3, 5)
gen1.add_point(6, 2)
gen1.add_derivative(3, 0)  # Maximum en x=3
output1 = f"{output_dir}/courbe_maximum.tex"
gen1.save_to_file(output1)
print(f"✅ Fichier généré : {output1}")
print("   → Maximum local en (3, 5)")
print("   → f'(3) = 0 (tangente horizontale)")
print()

# Exemple 2 : Courbe avec racines
print("📊 Génération 2 : Courbe avec racines")
print("-" * 70)
gen2 = CurveGenerator()
gen2.add_x_intercept(1)     # f(1) = 0
gen2.add_point(3, 4)
gen2.add_x_intercept(5)     # f(5) = 0
gen2.add_derivative(3, 0)   # Sommet en x=3
output2 = f"{output_dir}/courbe_racines.tex"
gen2.save_to_file(output2)
print(f"✅ Fichier généré : {output2}")
print("   → Racines en x=1 et x=5")
print("   → Sommet en (3, 4)")
print()

# Exemple 3 : Courbe avec tangente oblique
print("📊 Génération 3 : Courbe avec tangente oblique")
print("-" * 70)
gen3 = CurveGenerator()
gen3.add_point(0, 0)
gen3.add_point(2, 3)
gen3.add_point(4, 4)
gen3.add_derivative(2, 1)   # Tangente à 45° en x=2
output3 = f"{output_dir}/courbe_tangente_oblique.tex"
gen3.save_to_file(output3)
print(f"✅ Fichier généré : {output3}")
print("   → Tangente à 45° en x=2 (pente = 1)")
print("   → Points : (0,0), (2,3), (4,4)")
print()

# Exemple 4 : Courbe en S
print("📊 Génération 4 : Courbe en S (sigmoïde)")
print("-" * 70)
gen4 = CurveGenerator()
gen4.add_point(0, 0)
gen4.add_point(2, 2)
gen4.add_point(4, 4)
gen4.add_derivative(0, 0.5)  # Pente douce au début
gen4.add_derivative(4, 0.5)  # Pente douce à la fin
output4 = f"{output_dir}/courbe_sigmoide.tex"
gen4.save_to_file(output4)
print(f"✅ Fichier généré : {output4}")
print("   → Forme en S avec pentes douces aux extrémités")
print("   → f'(0) = 0.5, f'(4) = 0.5")
print()

# Afficher un exemple de métadonnées
print("=" * 70)
print("📖 EXEMPLE DE MÉTADONNÉES GÉNÉRÉES")
print("=" * 70)
print()
print(f"Fichier : {output1}")
print()

with open(output1, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    in_metadata = False
    for line in lines:
        if "INFORMATIONS SUR LA GÉNÉRATION" in line:
            in_metadata = True
        if in_metadata:
            print(line.rstrip())
        if "METADATA_JSON_END" in line:
            break

print()
print("=" * 70)
print("🎓 QUESTIONS QUE VOUS POUVEZ POSER À UNE IA")
print("=" * 70)
print()
print("1️⃣  'Quels sont les points de passage de courbe_maximum.tex ?'")
print("2️⃣  'Y a-t-il des extrema dans courbe_racines.tex ?'")
print("3️⃣  'Quelle est la pente de la tangente en x=2 dans courbe_tangente_oblique.tex ?'")
print("4️⃣  'Compare les courbes courbe_maximum.tex et courbe_sigmoide.tex'")
print("5️⃣  'Explique la différence entre courbe_racines.tex et courbe_maximum.tex'")
print()

print("=" * 70)
print("🔧 EXTRACTION DES MÉTADONNÉES")
print("=" * 70)
print()
print(f"Pour extraire les métadonnées, utilisez :")
print(f"  python3 scripts/extract_metadata.py {output1}")
print()

print("=" * 70)
print("✅ DÉMONSTRATION TERMINÉE")
print("=" * 70)
print()
print(f"📁 Les fichiers sont dans le dossier : {output_dir}/")
print("📚 Documentation : METADATA_INFO.md")
print("💡 Exemples de questions : EXEMPLES_QUESTIONS_IA.md")
print()
print("🎉 Vos courbes sont maintenant intelligentes et lisibles par les IA !")
print()
