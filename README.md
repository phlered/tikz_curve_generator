# 📈 Générateur de Courbes TikZ

Outil Python pour générer des courbes TikZ/LaTeX qui satisfont des contraintes mathématiques (valeurs, dérivées, racines).

## 🚀 Démarrage rapide

### Interface Web (Recommandé)

**En ligne** : https://phlered.github.io/tikz_curve_generator

**Localement** :
```bash
gencourbe           # Lance l'interface web
# ou : open web/index.html
```

Dans l'interface :
1. Ajoutez des contraintes : `f(3) = 5`, `f'(3) = 0`, `f(1) = 0`
2. Visualisez la courbe en temps réel
3. Cliquez sur "Générer le code Tikz de la courbe"
4. Téléchargez ou copiez le code TikZ

### Script Python

```python
from courbe_generator import CurveGenerator

gen = CurveGenerator()
gen.add_point(2, -1)      # f(2) = -1
gen.add_point(3, 5)       # f(3) = 5
gen.add_derivative(3, 0)  # f'(3) = 0 (extremum)
gen.add_x_intercept(1)    # f(1) = 0 (racine)

gen.save_to_file("ma_courbe.tex")
```

```bash
pdflatex ma_courbe.tex
```

## 📦 Installation

```bash
pip3 install numpy
```

Pour compiler le LaTeX :
```bash
brew install --cask mactex      # macOS
# ou : sudo apt install texlive-full  # Linux
```

## 🎯 Fonctionnalités

- ✅ Contraintes : valeurs `f(x)=y`, dérivées `f'(x)=slope`, racines `f(x)=0`
- ✅ Courbes de Bézier lisses avec prolongement parabolique
- ✅ Tangentes aux points de contrainte (rouge, pointillés épais)
- ✅ Prévisualisation interactive avec graduations d'axes
- ✅ Export TikZ/LaTeX prêt à compiler
- ✅ **Métadonnées intégrées** : Les fichiers TikZ incluent les contraintes utilisées (voir [METADATA_INFO.md](METADATA_INFO.md))

## 📖 API

### CurveGenerator

```python
gen = CurveGenerator()

# Ajouter des contraintes
gen.add_point(x, y)         # f(x) = y
gen.add_derivative(x, slope) # f'(x) = slope
gen.add_x_intercept(x)      # f(x) = 0

# Générer le fichier
gen.save_to_file(filename, standalone=True, show_tangents=True)

# Obtenir le code TikZ directement
tikz_code = gen.generate_tikz_code(show_tangents=True)
```

### Paramètres

- `standalone` : Génère un document LaTeX complet (True) ou juste le code TikZ (False)
- `show_tangents` : Affiche les tangentes en rouge pointillés épais

## 📝 Exemples

### Parabole avec racines

```python
gen = CurveGenerator()
gen.add_x_intercept(1)    # f(1) = 0
gen.add_point(5, 8)       # f(5) = 8 (sommet)
gen.add_x_intercept(9)    # f(9) = 0
gen.add_derivative(5, 0)  # f'(5) = 0
gen.save_to_file("parabole.tex")
```

### Fonction avec extrema

```python
gen = CurveGenerator()
gen.add_point(0, 0)
gen.add_point(2, 4)       # Maximum
gen.add_point(4, 1)
gen.add_derivative(2, 0)  # f'(2) = 0 (extremum)
gen.save_to_file("extrema.tex")
```

### Sans tangentes

```python
gen.save_to_file("courbe.tex", show_tangents=False)
```

### Pour inclusion dans un document

```python
gen.save_to_file("figure.tex", standalone=False)
```

Puis dans votre document LaTeX :
```latex
\begin{figure}
  \centering
  \input{figure.tex}
  \caption{Ma courbe}
\end{figure}
```

## 🌐 Interface Web

L'interface web offre :
- **Prévisualisation temps réel** avec Canvas
- **Graduations d'axes** (valeurs positives et négatives)
- **Import/Export JSON** de configurations
- **Téléchargement direct** du code TikZ
- **Métadonnées automatiques** dans le code généré
- **Prolongement de courbe** jusqu'aux bords de la fenêtre
- **Commande globale** : `gencourbe` (fonctionne de n'importe où)

## 🛠️ Utilisation Avancée

### Mode interactif (CLI)

```bash
python3 scripts/interactive.py
```

### Import depuis JSON

```bash
python3 scripts/from_json.py config.json
```

Format JSON :
```json
{
  "points": [[2, -1], [3, 5]],
  "derivatives": [[3, 0]],
  "x_intercepts": [1],
  "output": "courbe.tex"
}
```

### Scripts d'exemples

```bash
python3 scripts/examples.py           # Exemples de base
python3 scripts/examples_advanced.py  # Exemples avancés
python3 scripts/examples_tangents.py  # Démonstration tangentes
```

### Extraction des métadonnées

Les fichiers TikZ générés incluent des métadonnées sur les contraintes utilisées :

```bash
python3 scripts/extract_metadata.py courbe.tex
# Affiche : points de passage, dérivées, intersections

python3 scripts/extract_metadata.py courbe.tex --json
# Export au format JSON
```

📖 **Pour en savoir plus**, voir [METADATA_INFO.md](METADATA_INFO.md)

## 📁 Structure du Projet

```
courbes/
├── courbe_generator.py    # Module principal
├── gencourbe              # Script shell global
├── METADATA_INFO.md       # Documentation des métadonnées
├── web/
│   └── index.html         # Interface web complète
├── scripts/               # Scripts d'exemples et utilitaires
│   ├── examples.py
│   ├── examples_advanced.py
│   ├── examples_tangents.py
│   ├── interactive.py
│   ├── from_json.py
│   ├── extract_metadata.py  # Extraction des métadonnées
│   └── test_all.py
└── README.md              # Ce fichier
```

## 🔧 Comment ça marche ?

Le générateur utilise des **courbes de Bézier cubiques** pour créer des segments lisses entre les points. Pour chaque segment :

1. **Tri des contraintes** par valeur x
2. **Calcul des points de contrôle** Bézier pour satisfaire f(x), f'(x)
3. **Prolongement parabolique** aux extrémités (formule : y = y₀ + dy/dx·Δx + 0.25·d²y/dx²·Δx²)
4. **Génération TikZ** avec pgfplots

Les tangentes utilisent les dérivées premières et secondes des courbes de Bézier pour garantir la continuité C¹.

## ❓ Questions fréquentes

**Q: Puis-je avoir plusieurs contraintes au même x ?**  
R: Oui, sauf dérivée + valeur au même point (incohérent mathématiquement).

**Q: Les courbes sont-elles toujours convexes ?**  
R: Le prolongement parabolique préserve la convexité au voisinage des extrémités.

**Q: Comment changer l'épaisseur des tangentes ?**  
R: Modifiez `very thick` dans le code TikZ généré (ligne `\addplot[red, very thick, dashed]`).

**Q: Puis-je utiliser ceci pour des présentations ?**  
R: Oui ! Générez en mode `standalone=False` et incluez dans vos slides Beamer.

## 📄 Licence

MIT

---

**Bon tracé de courbes ! 📈🎨**
