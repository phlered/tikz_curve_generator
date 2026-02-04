# Métadonnées dans les fichiers TikZ générés

## Pourquoi ajouter des métadonnées ?

Les fichiers TikZ générés par ce projet contiennent maintenant des **métadonnées intégrées** qui permettent à une IA (ou à un humain) de lire facilement les contraintes utilisées pour générer la courbe.

## Format des métadonnées

Les métadonnées sont incluses en **double format** dans les commentaires LaTeX :

### 1. Format lisible par l'humain

```latex
% ========================================
% INFORMATIONS SUR LA GÉNÉRATION DE LA COURBE
% ========================================
%
% Cette courbe a été générée avec les contraintes suivantes :
%
% POINTS DE PASSAGE (la courbe passe par ces points) :
%   - Point 1: x = 0, y = 1
%   - Point 2: x = 3, y = 5
%   - Point 3: x = 6, y = 2
%
% DÉRIVÉES (pentes de la tangente) :
%   - En x = 3: f'(3) = 0 (tangente horizontale)
%
% ========================================
```

### 2. Format JSON structuré (lisible par machine)

```latex
% METADATA_JSON_START
% {
%   "generated_by": "CurveGenerator",
%   "generation_date": "2026-02-04T11:53:35.582183",
%   "constraints": {
%     "points": [
%       {"x": 0, "y": 1},
%       {"x": 3, "y": 5},
%       {"x": 6, "y": 2}
%     ],
%     "derivatives": [
%       {"x": 3, "slope": 0, "angle_degrees": 0.0}
%     ],
%     "x_intercepts": []
%   }
% }
% METADATA_JSON_END
```

## Informations contenues

Les métadonnées incluent :

1. **Points de passage** : Tous les points par lesquels la courbe passe
   - Coordonnées (x, y)
   - Indication si c'est une interception avec l'axe des x

2. **Dérivées (pentes des tangentes)** :
   - Position (x) où la dérivée est contrainte
   - Valeur de la pente (f'(x))
   - Angle en degrés pour faciliter l'interprétation
   - Description textuelle (horizontale, montante, descendante, etc.)

3. **Métadonnées techniques** :
   - Date de génération
   - Nom du générateur utilisé

## Utilisation avec une IA

Lorsque vous demandez à une IA d'analyser un fichier `.tex` généré, elle peut maintenant :

- **Lire les contraintes** utilisées pour créer la courbe
- **Extraire les valeurs exactes** des points et dérivées
- **Comprendre l'intention** derrière la courbe (maximum local, point d'inflexion, etc.)
- **Répondre à des questions** comme :
  - "Quelle est la valeur de f(3) ?"
  - "Quelle est la pente de la tangente en x=3 ?"
  - "Par quels points passe cette courbe ?"

## Exemple de question à poser à l'IA

> "En lisant le fichier courbe.tex, peux-tu me dire :
> - Quels sont les points de passage de la courbe ?
> - Y a-t-il des extrema locaux ? À quelle position ?
> - Quelle est la valeur de la dérivée aux points où elle est définie ?"

L'IA pourra répondre en lisant les métadonnées directement depuis les commentaires !

## Les IA lisent-elles les commentaires ?

**OUI !** Les modèles d'IA comme GPT-4, Claude, etc. lisent et comprennent très bien les commentaires. En fait :

- Les commentaires sont souvent **plus importants** que le code pour comprendre l'intention
- Le format JSON dans les commentaires est **parfaitement parsable** par une IA
- Le langage naturel dans les commentaires aide à **contextualiser** l'information

## Avantages de cette approche

✅ **Double utilité** : lisible par humain ET par machine  
✅ **Pas d'impact sur la compilation** : Ce sont des commentaires LaTeX  
✅ **Traçabilité** : On sait toujours comment la courbe a été générée  
✅ **Facilite le debugging** : En cas de problème, on voit les contraintes  
✅ **Réutilisable** : On peut extraire le JSON pour régénérer la courbe  

## Extraction programmatique des métadonnées

Si vous souhaitez extraire les métadonnées d'un fichier `.tex`, voici un exemple Python :

```python
import re
import json

def extract_metadata(tex_file):
    """Extrait les métadonnées JSON d'un fichier TikZ"""
    with open(tex_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Rechercher le bloc JSON
    pattern = r'% METADATA_JSON_START\n(.*?)\n% METADATA_JSON_END'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        json_str = match.group(1)
        # Retirer les % au début de chaque ligne
        json_str = re.sub(r'^%\s*', '', json_str, flags=re.MULTILINE)
        return json.loads(json_str)
    
    return None

# Utilisation
metadata = extract_metadata('courbe.tex')
print(f"Points: {metadata['constraints']['points']}")
print(f"Dérivées: {metadata['constraints']['derivatives']}")
```

## Conclusion

Cette approche combine le meilleur des deux mondes :
- **Lisibilité humaine** avec des descriptions en français
- **Parsabilité machine** avec un format JSON structuré
- **Compatibilité totale** avec LaTeX (ce sont juste des commentaires)

Les IA peuvent maintenant comprendre exactement comment vos courbes ont été générées ! 🎉
