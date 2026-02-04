#!/usr/bin/env python3
"""
Générateur de courbes à partir d'un fichier JSON de configuration
"""
import json
from courbe_generator import CurveGenerator


def generate_from_json(json_file: str, output_file: str = None):
    """Génère une courbe à partir d'un fichier JSON"""
    
    with open(json_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    gen = CurveGenerator()
    
    # Ajouter les points
    for point in config.get('points', []):
        gen.add_point(point['x'], point['y'])
    
    # Ajouter les dérivées
    for derivative in config.get('derivatives', []):
        gen.add_derivative(derivative['x'], derivative['slope'])
    
    # Ajouter les intersections
    for x in config.get('x_intercepts', []):
        gen.add_x_intercept(x)
    
    # Nom du fichier de sortie
    if output_file is None:
        output_file = config.get('output', 'courbe.tex')
    
    # Options
    standalone = config.get('standalone', True)
    
    gen.save_to_file(output_file, standalone=standalone)
    
    return output_file


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python3 from_json.py <fichier.json> [sortie.tex]")
        print("\nExemple de fichier JSON:")
        print("""{
  "points": [
    {"x": 2, "y": -1},
    {"x": 3, "y": 5},
    {"x": 5, "y": 2}
  ],
  "derivatives": [
    {"x": 3, "slope": 0}
  ],
  "x_intercepts": [],
  "output": "ma_courbe.tex",
  "standalone": true
}""")
        sys.exit(1)
    
    json_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        result = generate_from_json(json_file, output_file)
        print(f"✓ Courbe générée : {result}")
    except Exception as e:
        print(f"✗ Erreur : {e}")
        sys.exit(1)
