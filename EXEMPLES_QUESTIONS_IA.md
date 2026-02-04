# Exemples de questions pour l'IA

Voici des exemples de questions que vous pouvez poser à une IA après avoir généré un fichier `.tex` avec des métadonnées :

## 📋 Questions basiques

> **Utilisateur** : "Quels sont les points de passage de la courbe dans le fichier courbe.tex ?"
>
> **IA** : "D'après les métadonnées, la courbe passe par :
> - Point 1 : f(0) = 1
> - Point 2 : f(3) = 5  
> - Point 3 : f(6) = 2"

---

> **Utilisateur** : "Y a-t-il des extrema locaux dans courbe.tex ?"
>
> **IA** : "Oui, il y a un extremum local en x = 3, car f'(3) = 0 (la tangente est horizontale)."

---

> **Utilisateur** : "Quelle est la valeur de f(3) dans courbe_from_json.tex ?"
>
> **IA** : "f(3) = 5"

## 🔍 Questions avancées

> **Utilisateur** : "Analyse la courbe dans courbe.tex et décris son comportement."
>
> **IA** : "Cette courbe :
> - Part de f(0) = 1
> - Monte jusqu'à un maximum local en (3, 5) où f'(3) = 0
> - Redescend ensuite jusqu'à f(6) = 2
> 
> C'est typiquement le comportement d'une fonction avec un maximum local."

---

> **Utilisateur** : "Compare les courbes de courbe.tex et courbe_from_json.tex"
>
> **IA** : "Les deux courbes ont des comportements similaires avec un extremum en x=3, mais :
> - courbe.tex : points (0,1), (3,5), (6,2)
> - courbe_from_json.tex : points (2,-1), (3,5), (5,2)
> 
> La deuxième courbe part plus bas (y=-1) et couvre une plage d'abscisses plus courte."

## 🎓 Questions pédagogiques

> **Utilisateur** : "Explique à un élève de terminale ce que représentent les informations dans courbe.tex"
>
> **IA** : "Ce fichier décrit une courbe mathématique avec :
> 
> **Points de passage** : Ce sont des coordonnées exactes par lesquelles la courbe passe :
> - En x = 0, la courbe vaut y = 1
> - En x = 3, la courbe vaut y = 5
> - En x = 6, la courbe vaut y = 2
> 
> **Dérivée** : En x = 3, la pente est nulle (f'(3) = 0), ce qui signifie que la tangente est horizontale. C'est un **maximum local** car la courbe monte avant (y passe de 1 à 5) puis descend après (y passe de 5 à 2)."

## 🧮 Questions de calcul

> **Utilisateur** : "Quel est l'angle de la tangente en x=3 ?"
>
> **IA** : "L'angle est de 0° car f'(3) = 0 (tangente horizontale)."

---

> **Utilisateur** : "Si je voulais ajouter un point d'inflexion, quelles contraintes devrais-je ajouter ?"
>
> **IA** : "Pour un point d'inflexion en x = 4 par exemple, tu devrais :
> 1. Ajouter un point : `gen.add_point(4, y)` (avec la valeur y désirée)
> 2. La dérivée seconde devrait être nulle, mais ce générateur ne gère que les dérivées premières
> 
> Une alternative est d'utiliser une dérivée qui 'change de signe' entre deux segments."

## 🔄 Régénération

> **Utilisateur** : "Peux-tu me générer le code Python pour recréer la courbe de courbe_from_json.tex ?"
>
> **IA** : "Voici le code :
> ```python
> from courbe_generator import CurveGenerator
> 
> gen = CurveGenerator()
> gen.add_point(2, -1)
> gen.add_point(3, 5)
> gen.add_point(5, 2)
> gen.add_derivative(3, 0)
> gen.save_to_file("courbe_regenerated.tex")
> ```"

## 💡 Questions de design

> **Utilisateur** : "Je veux une courbe qui ressemble à courbe.tex mais avec le maximum plus haut. Comment faire ?"
>
> **IA** : "Tu peux modifier la valeur du point en x=3. Par exemple :
> ```python
> gen = CurveGenerator()
> gen.add_point(0, 1)
> gen.add_point(3, 8)      # Au lieu de 5, monte jusqu'à 8
> gen.add_point(6, 2)
> gen.add_derivative(3, 0)
> gen.save_to_file("courbe_plus_haute.tex")
> ```"

## ⚙️ Questions techniques

> **Utilisateur** : "Quand ce fichier a-t-il été généré ?"
>
> **IA** : "D'après les métadonnées, ce fichier a été généré le 4 février 2026 à 11:53:35."

---

> **Utilisateur** : "Quel générateur a créé ce fichier ?"
>
> **IA** : "Ce fichier a été créé avec CurveGenerator."

## 📊 Analyse multi-fichiers

> **Utilisateur** : "Analyse tous les fichiers .tex du dossier et dis-moi lequel a le plus de contraintes"
>
> **IA** : "Après analyse :
> - courbe.tex : 3 points + 1 dérivée = 4 contraintes
> - courbe_from_json.tex : 3 points + 1 dérivée = 4 contraintes
> 
> Les deux fichiers ont le même nombre de contraintes."

---

Ces exemples montrent que les métadonnées permettent une interaction riche et informative avec l'IA ! 🎉
