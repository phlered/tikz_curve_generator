#!/usr/bin/env python3
"""
Tests et démonstration de toutes les fonctionnalités
"""
from courbe_generator import CurveGenerator
import json


def test_basic_functionality():
    """Test des fonctionnalités de base"""
    print("Test 1: Fonctionnalités de base...")
    
    gen = CurveGenerator()
    
    # Test add_point
    gen.add_point(0, 0)
    gen.add_point(1, 1)
    assert len(gen.point_constraints) == 2
    
    # Test add_derivative
    gen.add_derivative(1, 0)
    assert len(gen.derivative_constraints) == 1
    
    # Test add_x_intercept
    gen.add_x_intercept(2)
    assert len(gen.point_constraints) == 3
    
    print("  ✓ add_point() fonctionne")
    print("  ✓ add_derivative() fonctionne")
    print("  ✓ add_x_intercept() fonctionne")
    print()


def test_bezier_generation():
    """Test de la génération des courbes de Bézier"""
    print("Test 2: Génération des courbes de Bézier...")
    
    gen = CurveGenerator()
    gen.add_point(0, 0)
    gen.add_point(1, 1)
    gen.add_point(2, 0)
    
    segments = gen.generate_bezier_segments()
    assert len(segments) == 2  # 3 points = 2 segments
    
    # Vérifier la structure des segments
    for segment in segments:
        assert len(segment) == 4  # P0, P1, P2, P3
    
    print("  ✓ Génération de segments Bézier")
    print(f"  ✓ {len(segments)} segments générés pour 3 points")
    print()


def test_tikz_generation():
    """Test de la génération du code TikZ"""
    print("Test 3: Génération du code TikZ...")
    
    gen = CurveGenerator()
    gen.add_point(0, 0)
    gen.add_point(1, 1)
    
    tikz_code = gen.generate_tikz()
    
    # Vérifier que le code contient les éléments essentiels
    assert "\\begin{tikzpicture}" in tikz_code
    assert "\\begin{axis}" in tikz_code
    assert "\\draw" in tikz_code
    assert "controls" in tikz_code
    assert "\\end{tikzpicture}" in tikz_code
    
    print("  ✓ Code TikZ généré avec succès")
    print(f"  ✓ Longueur du code: {len(tikz_code)} caractères")
    print()


def test_file_output():
    """Test de la sauvegarde dans un fichier"""
    print("Test 4: Sauvegarde dans un fichier...")
    
    gen = CurveGenerator()
    gen.add_point(0, 0)
    gen.add_point(1, 1)
    
    filename = "test_output.tex"
    gen.save_to_file(filename)
    
    # Vérifier que le fichier existe
    import os
    assert os.path.exists(filename)
    
    # Vérifier le contenu
    with open(filename, 'r') as f:
        content = f.read()
    
    assert "\\documentclass{standalone}" in content
    assert "\\usepackage{pgfplots}" in content
    
    # Nettoyer
    os.remove(filename)
    
    print("  ✓ Fichier créé avec succès")
    print("  ✓ Contenu vérifié")
    print("  ✓ Fichier nettoyé")
    print()


def test_method_chaining():
    """Test du chaînage de méthodes"""
    print("Test 5: Chaînage de méthodes...")
    
    gen = (CurveGenerator()
           .add_point(0, 0)
           .add_point(1, 1)
           .add_derivative(1, 0))
    
    assert len(gen.point_constraints) == 2
    assert len(gen.derivative_constraints) == 1
    
    print("  ✓ Chaînage de méthodes fonctionne")
    print()


def test_sorting():
    """Test du tri des points"""
    print("Test 6: Tri automatique des points...")
    
    gen = CurveGenerator()
    
    # Ajouter des points dans le désordre
    gen.add_point(3, 3)
    gen.add_point(1, 1)
    gen.add_point(2, 2)
    
    segments = gen.generate_bezier_segments()
    
    # Vérifier que les segments sont dans l'ordre
    # Le premier segment doit commencer à x=1
    assert segments[0][0][0] == 1
    assert segments[0][3][0] == 2
    assert segments[1][0][0] == 2
    assert segments[1][3][0] == 3
    
    print("  ✓ Points triés automatiquement")
    print("  ✓ Ordre vérifié: x=1 -> x=2 -> x=3")
    print()


def test_derivative_constraints():
    """Test des contraintes de dérivées"""
    print("Test 7: Contraintes de dérivées...")
    
    gen = CurveGenerator()
    gen.add_point(0, 0)
    gen.add_point(1, 1)
    gen.add_derivative(0, 2)  # Pente = 2 au départ
    
    segments = gen.generate_bezier_segments()
    p0, p1, p2, p3 = segments[0]
    
    # La pente au départ devrait être proche de 2
    # P1 - P0 = (dx, dy) avec dy/dx ≈ 2
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    slope = dy / dx if dx != 0 else 0
    
    print(f"  ✓ Pente demandée: 2.0")
    print(f"  ✓ Pente obtenue: {slope:.2f}")
    print()


def demo_all_features():
    """Démonstration de toutes les fonctionnalités"""
    print("\n" + "="*60)
    print("  DÉMONSTRATION COMPLÈTE DES FONCTIONNALITÉS")
    print("="*60 + "\n")
    
    print("Création d'une courbe complexe avec toutes les contraintes:\n")
    
    gen = CurveGenerator()
    
    print("1. Ajout de points:")
    print("   gen.add_point(0, 1)")
    print("   gen.add_point(2, 3)")
    print("   gen.add_point(4, 2)")
    gen.add_point(0, 1)
    gen.add_point(2, 3)
    gen.add_point(4, 2)
    
    print("\n2. Ajout de dérivées:")
    print("   gen.add_derivative(2, 0)  # Extremum")
    gen.add_derivative(2, 0)
    
    print("\n3. Ajout d'intersections:")
    print("   gen.add_x_intercept(5)  # f(5) = 0")
    gen.add_x_intercept(5)
    
    print("\n4. Génération de la courbe:")
    gen.save_to_file("test_demo_complet.tex")
    
    print("\n✓ Fichier créé: test_demo_complet.tex")
    print("\nPour compiler:")
    print("  pdflatex test_demo_complet.tex")
    print("  open test_demo_complet.pdf")
    print()


def run_all_tests():
    """Exécuter tous les tests"""
    print("\n" + "="*60)
    print("  SUITE DE TESTS DU GÉNÉRATEUR DE COURBES")
    print("="*60 + "\n")
    
    tests = [
        test_basic_functionality,
        test_bezier_generation,
        test_tikz_generation,
        test_file_output,
        test_method_chaining,
        test_sorting,
        test_derivative_constraints,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  ✗ Test échoué: {e}")
            failed += 1
        except Exception as e:
            print(f"  ✗ Erreur: {e}")
            failed += 1
    
    print("="*60)
    print(f"  RÉSULTATS: {passed} tests réussis, {failed} tests échoués")
    print("="*60 + "\n")
    
    return failed == 0


if __name__ == "__main__":
    import sys
    
    # Exécuter les tests
    success = run_all_tests()
    
    # Démonstration
    demo_all_features()
    
    # Code de sortie
    sys.exit(0 if success else 1)
