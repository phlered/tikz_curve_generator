#!/usr/bin/env python3
"""
Générateur de courbes TikZ avec contraintes
"""
import numpy as np
from typing import List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class PointConstraint:
    """Contrainte sur la valeur de la fonction en un point"""
    x: float
    y: float


@dataclass
class DerivativeConstraint:
    """Contrainte sur la dérivée en un point"""
    x: float
    slope: float


class CurveGenerator:
    """Générateur de courbes satisfaisant des contraintes"""
    
    def __init__(self):
        self.point_constraints: List[PointConstraint] = []
        self.derivative_constraints: List[DerivativeConstraint] = []
        
    def add_point(self, x: float, y: float):
        """Ajoute une contrainte de point: f(x) = y"""
        self.point_constraints.append(PointConstraint(x, y))
        return self
        
    def add_derivative(self, x: float, slope: float):
        """Ajoute une contrainte de dérivée: f'(x) = slope"""
        self.derivative_constraints.append(DerivativeConstraint(x, slope))
        return self
    
    def add_x_intercept(self, x: float):
        """Ajoute une contrainte d'intersection avec l'axe x: f(x) = 0"""
        return self.add_point(x, 0)
    
    def generate_bezier_segments(self) -> List[Tuple[Tuple[float, float], ...]]:
        """
        Génère des segments de courbes de Bézier cubiques reliant les points
        avec les contraintes de dérivées
        """
        # Trier les points par x
        points = sorted(self.point_constraints, key=lambda p: p.x)
        
        if len(points) < 2:
            raise ValueError("Au moins 2 points sont nécessaires")
        
        segments = []
        
        for i in range(len(points) - 1):
            p0 = (points[i].x, points[i].y)
            p3 = (points[i + 1].x, points[i + 1].y)
            
            # Calculer les points de contrôle intermédiaires
            dx = p3[0] - p0[0]
            
            # Chercher les contraintes de dérivées aux points
            slope0 = self._get_slope_at(points[i].x)
            slope1 = self._get_slope_at(points[i + 1].x)
            
            # Si pas de contrainte de dérivée, utiliser une pente par défaut
            if slope0 is None:
                slope0 = (p3[1] - p0[1]) / dx if dx != 0 else 0
            if slope1 is None:
                slope1 = (p3[1] - p0[1]) / dx if dx != 0 else 0
            
            # Points de contrôle pour courbe de Bézier cubique
            # La distance des points de contrôle influence la courbure
            control_distance = dx / 3
            
            p1 = (p0[0] + control_distance, p0[1] + slope0 * control_distance)
            p2 = (p3[0] - control_distance, p3[1] - slope1 * control_distance)
            
            segments.append((p0, p1, p2, p3))
        
        return segments
    
    def _get_slope_at(self, x: float) -> Optional[float]:
        """Récupère la pente à un point x si elle existe"""
        for constraint in self.derivative_constraints:
            if abs(constraint.x - x) < 1e-6:
                return constraint.slope
        return None
    
    def generate_tikz(self, 
                     xmin: float = None, 
                     xmax: float = None,
                     ymin: float = None,
                     ymax: float = None,
                     grid: bool = True,
                     grid_step_x: float = 1,
                     grid_step_y: float = 1,
                     show_points: bool = False,
                     show_tangents: bool = True,
                     show_point_coords: bool = False,
                     points_to_show: List[int] = None,
                     tangents_to_show: List[int] = None) -> str:
        """Génère le code TikZ pour la courbe"""
        
        segments = self.generate_bezier_segments()
        
        # Calculer les limites si non fournies
        all_points = [(p.x, p.y) for p in self.point_constraints]
        if xmin is None:
            xmin = min(p[0] for p in all_points) - 1
        if xmax is None:
            xmax = max(p[0] for p in all_points) + 1
        if ymin is None:
            ymin = min(p[1] for p in all_points) - 1
        if ymax is None:
            ymax = max(p[1] for p in all_points) + 1
        
        # Générer le code TikZ
        tikz = []
        tikz.append("\\begin{tikzpicture}")
        tikz.append(f"  \\begin{{axis}}[")
        tikz.append(f"    xmin={xmin}, xmax={xmax},")
        tikz.append(f"    ymin={ymin}, ymax={ymax},")
        tikz.append(f"    axis lines=middle,")
        tikz.append(f"    xlabel=$x$,")
        tikz.append(f"    ylabel=$y$,")
        if grid:
            tikz.append(f"    grid=both,")
            tikz.append(f"    xmajorgrids=true,")
            tikz.append(f"    ymajorgrids=true,")
            tikz.append(f"    xtick distance={grid_step_x},")
            tikz.append(f"    ytick distance={grid_step_y},")
        tikz.append(f"    width=12cm,")
        tikz.append(f"    height=8cm,")
        tikz.append(f"  ]")
        
        # Ajouter la courbe avec prolongements
        tikz.append("    \\draw[black, very thick, smooth]")
        
        # Calculer le prolongement au début avec courbe de Bézier
        first_segment = segments[0]
        p0 = first_segment[0]
        p1 = first_segment[1]
        p2_first = first_segment[2]
        
        # Extrapoler tout le segment en miroir pour maintenir la courbure
        dx = p0[0] - xmin
        if dx > 0 and len(segments) > 0:
            # Extrapoler en utilisant la courbure du premier segment
            # On "reflet" le segment de manière à continuer la courbure
            ratio = dx / (p0[0] - xmin) if p0[0] > xmin else 1
            
            # Vecteur de la tangente au point p0 (dérivée de Bézier en t=0)
            tangent_x = 3 * (p1[0] - p0[0])
            tangent_y = 3 * (p1[1] - p0[1])
            
            # Calculer la dérivée seconde (courbure) au point p0
            d2_x = 6 * (p0[0] - 2*p1[0] + p2_first[0])
            d2_y = 6 * (p0[1] - 2*p1[1] + p2_first[1])
            
            # Point de départ avec extrapolation parabolique
            x_start = xmin
            y_start = p0[1] - tangent_y / tangent_x * dx + 0.25 * d2_y / tangent_x**2 * dx**2
            
            # Points de contrôle pour le prolongement
            ctrl2_x = p0[0] - tangent_x / 3
            ctrl2_y = p0[1] - tangent_y / 3
            
            ctrl1_x = x_start + (ctrl2_x - x_start) * 0.66
            ctrl1_y = y_start + (ctrl2_y - y_start) * 0.66
            
            tikz.append(f"      ({x_start:.3f}, {y_start:.3f})")
            tikz.append(f"      .. controls ({ctrl1_x:.3f}, {ctrl1_y:.3f}) and ({ctrl2_x:.3f}, {ctrl2_y:.3f}) ..")
            tikz.append(f"      ({p0[0]:.3f}, {p0[1]:.3f})")
        else:
            tikz.append(f"      ({p0[0]:.3f}, {p0[1]:.3f})")
        
        # Ajouter tous les segments
        for i, segment in enumerate(segments):
            p0_seg, p1_seg, p2_seg, p3_seg = segment
            tikz.append(f"      .. controls ({p1_seg[0]:.3f}, {p1_seg[1]:.3f}) and ({p2_seg[0]:.3f}, {p2_seg[1]:.3f}) ..")
            tikz.append(f"      ({p3_seg[0]:.3f}, {p3_seg[1]:.3f})")
        
        # Calculer le prolongement à la fin avec courbe de Bézier
        last_segment = segments[-1]
        p1_last = last_segment[1]
        p2 = last_segment[2]
        p3 = last_segment[3]
        
        dx_end = xmax - p3[0]
        if dx_end > 0 and len(segments) > 0:
            # Vecteur de la tangente au point p3 (dérivée de Bézier en t=1)
            tangent_x = 3 * (p3[0] - p2[0])
            tangent_y = 3 * (p3[1] - p2[1])
            
            # Calculer la dérivée seconde au point p3
            d2_x = 6 * (p3[0] - 2*p2[0] + p1_last[0])
            d2_y = 6 * (p3[1] - 2*p2[1] + p1_last[1])
            
            # Point d'arrivée avec extrapolation parabolique
            x_end = xmax
            y_end = p3[1] + tangent_y / tangent_x * dx_end + 0.25 * d2_y / tangent_x**2 * dx_end**2
            
            # Points de contrôle pour le prolongement
            ctrl1_x = p3[0] + tangent_x / 3
            ctrl1_y = p3[1] + tangent_y / 3
            
            ctrl2_x = x_end - (x_end - ctrl1_x) * 0.66
            ctrl2_y = y_end - (y_end - ctrl1_y) * 0.66
            
            tikz.append(f"      .. controls ({ctrl1_x:.3f}, {ctrl1_y:.3f}) and ({ctrl2_x:.3f}, {ctrl2_y:.3f}) ..")
            tikz.append(f"      ({x_end:.3f}, {y_end:.3f})")
        
        tikz.append("    ;")
        
        # Ajouter les points si demandé
        if show_points:
            for i, p in enumerate(self.point_constraints):
                if points_to_show is None or i in points_to_show:
                    if show_point_coords:
                        tikz.append(f"    \\filldraw[red] ({p.x}, {p.y}) circle (2.5pt) node[above right] {{$({p.x}, {p.y})$}};")
                    else:
                        tikz.append(f"    \\filldraw[red] ({p.x}, {p.y}) circle (2.5pt);")
        
        # Ajouter les tangentes si demandé
        if show_tangents:
            for i, deriv in enumerate(self.derivative_constraints):
                if tangents_to_show is None or i in tangents_to_show:
                    # Trouver si ce point existe dans les contraintes
                    point_y = None
                    for p in self.point_constraints:
                        if abs(p.x - deriv.x) < 1e-6:
                            point_y = p.y
                            break
                    
                    if point_y is not None:
                        # Prolonger la tangente jusqu'aux bords
                        # Calculer les intersections avec les limites du graphique
                        if abs(deriv.slope) < 1e-6:  # Tangente horizontale
                            x1, y1 = xmin, point_y
                            x2, y2 = xmax, point_y
                        else:
                            # Point de départ et d'arrivée en utilisant les limites
                            # Tester intersection avec les 4 bords
                            points = []
                            # Bord gauche (x = xmin)
                            y_left = point_y + deriv.slope * (xmin - deriv.x)
                            if ymin <= y_left <= ymax:
                                points.append((xmin, y_left))
                            # Bord droit (x = xmax)
                            y_right = point_y + deriv.slope * (xmax - deriv.x)
                            if ymin <= y_right <= ymax:
                                points.append((xmax, y_right))
                            # Bord bas (y = ymin)
                            if abs(deriv.slope) > 1e-6:
                                x_bottom = deriv.x + (ymin - point_y) / deriv.slope
                                if xmin <= x_bottom <= xmax:
                                    points.append((x_bottom, ymin))
                            # Bord haut (y = ymax)
                            if abs(deriv.slope) > 1e-6:
                                x_top = deriv.x + (ymax - point_y) / deriv.slope
                                if xmin <= x_top <= xmax:
                                    points.append((x_top, ymax))
                            
                            if len(points) >= 2:
                                x1, y1 = points[0]
                                x2, y2 = points[-1]
                            else:
                                # Fallback : utiliser une longueur fixe
                                tang_length = max(xmax - xmin, ymax - ymin)
                                x1 = deriv.x - tang_length / 2
                                y1 = point_y - deriv.slope * tang_length / 2
                                x2 = deriv.x + tang_length / 2
                                y2 = point_y + deriv.slope * tang_length / 2
                        
                        tikz.append(f"    \\draw[red, very thick, dashed] ({x1:.3f}, {y1:.3f}) -- ({x2:.3f}, {y2:.3f});")
        
        tikz.append("  \\end{axis}")
        tikz.append("\\end{tikzpicture}")
        
        return "\n".join(tikz)
    
    def save_to_file(self, filename: str = "courbe.tex", standalone: bool = True, show_tangents: bool = True, 
                     show_points: bool = False, show_point_coords: bool = False,
                     points_to_show: List[int] = None, tangents_to_show: List[int] = None,
                     xmin: float = None, xmax: float = None, ymin: float = None, ymax: float = None,
                     grid_step_x: float = 1, grid_step_y: float = 1):
        """Sauvegarde la courbe dans un fichier .tex"""
        
        tikz_code = self.generate_tikz(
            show_tangents=show_tangents, 
            show_points=show_points, 
            show_point_coords=show_point_coords,
            points_to_show=points_to_show, 
            tangents_to_show=tangents_to_show,
            xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax,
            grid_step_x=grid_step_x, grid_step_y=grid_step_y
        )
        
        # Générer les métadonnées en JSON
        metadata = self._generate_metadata_json()
        metadata_comments = self._generate_metadata_natural_language()
        
        if standalone:
            content = f"""\\documentclass{{standalone}}
\\usepackage{{pgfplots}}
\\pgfplotsset{{compat=1.18}}

{metadata_comments}

% METADATA_JSON_START
% {metadata}
% METADATA_JSON_END

\\begin{{document}}
{tikz_code}
\\end{{document}}
"""
        else:
            content = f"""{metadata_comments}

% METADATA_JSON_START
% {metadata}
% METADATA_JSON_END

{tikz_code}"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Courbe sauvegardée dans {filename}")
    
    def _generate_metadata_json(self) -> str:
        """Génère les métadonnées au format JSON pour le fichier TikZ"""
        import json
        
        metadata = {
            "generated_by": "CurveGenerator",
            "generation_date": self._get_current_date(),
            "constraints": {
                "points": [{"x": p.x, "y": p.y} for p in self.point_constraints],
                "derivatives": [{"x": d.x, "slope": d.slope, "angle_degrees": round(np.degrees(np.arctan(d.slope)), 2)} 
                               for d in self.derivative_constraints],
                "x_intercepts": [p.x for p in self.point_constraints if abs(p.y) < 1e-6]
            }
        }
        
        return json.dumps(metadata, ensure_ascii=False, indent=2)
    
    def _generate_metadata_natural_language(self) -> str:
        """Génère les métadonnées en langage naturel pour le fichier TikZ"""
        lines = [
            "% ========================================",
            "% INFORMATIONS SUR LA GÉNÉRATION DE LA COURBE",
            "% ========================================",
            "%",
            "% Cette courbe a été générée avec les contraintes suivantes :",
            "%"
        ]
        
        # Points de passage
        if self.point_constraints:
            lines.append("% POINTS DE PASSAGE (la courbe passe par ces points) :")
            for i, p in enumerate(self.point_constraints, 1):
                if abs(p.y) < 1e-6:
                    lines.append(f"%   - Point {i}: x = {p.x}, y = {p.y} (interception avec l'axe des x)")
                else:
                    lines.append(f"%   - Point {i}: x = {p.x}, y = {p.y}")
            lines.append("%")
        
        # Dérivées (tangentes)
        if self.derivative_constraints:
            lines.append("% DÉRIVÉES (pentes de la tangente) :")
            for i, d in enumerate(self.derivative_constraints, 1):
                angle = np.degrees(np.arctan(d.slope))
                if abs(d.slope) < 1e-6:
                    lines.append(f"%   - En x = {d.x}: f'({d.x}) = {d.slope} (tangente horizontale)")
                elif abs(d.slope - 1) < 1e-6:
                    lines.append(f"%   - En x = {d.x}: f'({d.x}) = {d.slope} (tangente à 45°)")
                elif d.slope > 0:
                    lines.append(f"%   - En x = {d.x}: f'({d.x}) = {d.slope} (tangente montante, angle ≈ {angle:.1f}°)")
                else:
                    lines.append(f"%   - En x = {d.x}: f'({d.x}) = {d.slope} (tangente descendante, angle ≈ {angle:.1f}°)")
            lines.append("%")
        
        lines.append("% ========================================")
        
        return "\n".join(lines)
    
    def _get_current_date(self) -> str:
        """Retourne la date actuelle au format ISO"""
        from datetime import datetime
        return datetime.now().isoformat()


if __name__ == "__main__":
    # Exemple d'utilisation
    gen = CurveGenerator()
    
    # Ajouter des contraintes
    gen.add_point(0, 1)      # f(0) = 1
    gen.add_point(3, 5)      # f(3) = 5
    gen.add_point(6, 2)      # f(6) = 2
    gen.add_derivative(3, 0) # f'(3) = 0 (sommet)
    
    # Générer et sauvegarder
    gen.save_to_file("courbe.tex")
    print("\nPour compiler: pdflatex courbe.tex")
