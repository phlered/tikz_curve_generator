# Guide Rapide : Métadonnées dans les fichiers TikZ

## 🎯 Objectif

Permettre à une IA de lire et comprendre les contraintes utilisées pour générer une courbe TikZ.

## ✅ Ce qui a été fait

### 1. Ajout automatique de métadonnées

Chaque fichier `.tex` généré contient maintenant :

- **Commentaires en français** : Description claire des contraintes
- **JSON structuré** : Données parsables par machine
- **Informations complètes** : Points, dérivées, angles, dates

### 2. Script d'extraction

```bash
python3 scripts/extract_metadata.py courbe.tex
```

Affiche de manière lisible toutes les contraintes.

### 3. Documentation complète

- [METADATA_INFO.md](METADATA_INFO.md) - Explication technique complète
- [EXEMPLES_QUESTIONS_IA.md](EXEMPLES_QUESTIONS_IA.md) - Exemples d'utilisation avec IA

## 🚀 Utilisation

### Générer une courbe avec métadonnées

```python
from courbe_generator import CurveGenerator

gen = CurveGenerator()
gen.add_point(0, 1)
gen.add_point(3, 5)
gen.add_point(6, 2)
gen.add_derivative(3, 0)
gen.save_to_file("ma_courbe.tex")
```

Le fichier généré contiendra automatiquement :
```latex
% POINTS DE PASSAGE (la courbe passe par ces points) :
%   - Point 1: x = 0, y = 1
%   - Point 2: x = 3, y = 5
%   - Point 3: x = 6, y = 2
%
% DÉRIVÉES (pentes de la tangente) :
%   - En x = 3: f'(3) = 0 (tangente horizontale)
```

### Interroger une IA

Demandez simplement :

> "Lis le fichier courbe.tex et dis-moi quelles sont les contraintes utilisées pour générer cette courbe"

L'IA pourra répondre en lisant les commentaires !

### Extraire programmatiquement

```python
import re, json

def extract_metadata(tex_file):
    with open(tex_file, 'r') as f:
        content = f.read()
    match = re.search(r'% METADATA_JSON_START\n(.*?)\n% METADATA_JSON_END', 
                     content, re.DOTALL)
    if match:
        json_str = re.sub(r'^%\s*', '', match.group(1), flags=re.MULTILINE)
        return json.loads(json_str)
    return None

metadata = extract_metadata('courbe.tex')
print(f"Points: {metadata['constraints']['points']}")
```

## ✨ Avantages

1. **Traçabilité** : On sait toujours comment une courbe a été générée
2. **Reproductibilité** : On peut régénérer la courbe à partir des métadonnées
3. **Analyse par IA** : Les IA peuvent comprendre la courbe sans la visualiser
4. **Pédagogie** : Les étudiants comprennent les contraintes mathématiques
5. **Debugging** : Facile de vérifier si les contraintes sont correctes

## 🤖 Les IA lisent-elles les commentaires ?

**OUI !** Les modèles d'IA modernes (GPT-4, Claude, etc.) :
- ✅ Lisent et comprennent parfaitement les commentaires
- ✅ Peuvent parser du JSON dans les commentaires
- ✅ Utilisent les commentaires pour comprendre le contexte
- ✅ Préfèrent même les commentaires explicites au code seul

## 📖 Format recommandé

Nous utilisons un **double format** :

1. **Langage naturel** (français) - pour les humains
2. **JSON** - pour le parsing automatique

C'est le meilleur compromis entre lisibilité humaine et machine-readable !

## 🔧 Personnalisation

Pour modifier le format des métadonnées, éditez les méthodes dans [courbe_generator.py](courbe_generator.py) :

- `_generate_metadata_json()` - Format JSON structuré
- `_generate_metadata_natural_language()` - Format texte français

## 📚 Documentation complète

- **Technique** : [METADATA_INFO.md](METADATA_INFO.md)
- **Exemples** : [EXEMPLES_QUESTIONS_IA.md](EXEMPLES_QUESTIONS_IA.md)  
- **Général** : [README.md](README.md)

---

**Les métadonnées rendent vos courbes intelligentes ! 🎉**
