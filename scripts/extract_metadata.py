#!/usr/bin/env python3
"""
Script utilitaire pour extraire et afficher les métadonnées d'un fichier TikZ généré
"""
import re
import json
import sys


def extract_metadata_json(tex_file):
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


def display_metadata(metadata):
    """Affiche les métadonnées de manière lisible"""
    if not metadata:
        print("❌ Aucune métadonnée trouvée dans ce fichier.")
        return
    
    print("📊 MÉTADONNÉES DE LA COURBE")
    print("=" * 60)
    
    # Informations générales
    print(f"\n🔧 Générateur: {metadata.get('generated_by', 'Inconnu')}")
    print(f"📅 Date: {metadata.get('generation_date', 'Inconnue')}")
    
    # Contraintes
    constraints = metadata.get('constraints', {})
    
    # Points
    points = constraints.get('points', [])
    if points:
        print(f"\n📍 POINTS DE PASSAGE ({len(points)}):")
        for i, pt in enumerate(points, 1):
            print(f"   Point {i}: f({pt['x']}) = {pt['y']}")
    
    # Dérivées
    derivatives = constraints.get('derivatives', [])
    if derivatives:
        print(f"\n📐 DÉRIVÉES ({len(derivatives)}):")
        for i, deriv in enumerate(derivatives, 1):
            slope = deriv['slope']
            angle = deriv.get('angle_degrees', 0)
            
            # Description de la pente
            if abs(slope) < 1e-6:
                desc = "(horizontale)"
            elif slope > 0:
                desc = f"(montante, {angle:.1f}°)"
            else:
                desc = f"(descendante, {angle:.1f}°)"
            
            print(f"   Dérivée {i}: f'({deriv['x']}) = {slope} {desc}")
    
    # Intersections avec l'axe des x
    x_intercepts = constraints.get('x_intercepts', [])
    if x_intercepts:
        print(f"\n🎯 INTERSECTIONS AVEC L'AXE DES X ({len(x_intercepts)}):")
        for x in x_intercepts:
            print(f"   x = {x}")
    
    print("\n" + "=" * 60)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 extract_metadata.py <fichier.tex>")
        print("\nExtrait et affiche les métadonnées d'un fichier TikZ généré.")
        sys.exit(1)
    
    tex_file = sys.argv[1]
    
    try:
        metadata = extract_metadata_json(tex_file)
        display_metadata(metadata)
        
        # Option pour exporter en JSON
        if len(sys.argv) > 2 and sys.argv[2] == '--json':
            if metadata:
                print("\n📄 Export JSON:")
                print(json.dumps(metadata, ensure_ascii=False, indent=2))
        
    except FileNotFoundError:
        print(f"❌ Erreur: Le fichier '{tex_file}' n'existe pas.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur lors de l'extraction: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
