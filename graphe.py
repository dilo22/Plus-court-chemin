from trapeze import Trapeze
import math

class GrapheTrapezes:
    def __init__(self, liste_trapezes, liste_batiments):
        self.trapezes = liste_trapezes
        self.batiments = liste_batiments  
        self.construire_graphe()

    def construire_graphe(self):
        """
        Connecte les trapezes entre eux s'ils sont adjacents et qu'aucun batiment ne bloque le passage
        """
        for i in range(len(self.trapezes)):
            t1 = self.trapezes[i]
            for j in range(i + 1, len(self.trapezes)):
                t2 = self.trapezes[j]
                if self.sont_adjacents(t1, t2):
                    if not self.segment_coupe_batiment(t1.centre(), t2.centre()):
                        distance = self.calculer_distance(t1, t2)
                        t1.voisins.append((t2, distance))
                        t2.voisins.append((t1, distance))

    def sont_adjacents(self, t1, t2):
        """
        Verifie si deux trapezes sont adjacents
        """
        meme_abscisse = (abs(t1.x2 - t2.x1) <= 0.000001 or abs(t1.x1 - t2.x2) <= 0.000001)
        superposition_ordonnees = not (t1.y_top <= t2.y_bottom or t2.y_top <= t1.y_bottom)

        meme_ordonnee = (abs(t1.y_top - t2.y_bottom) <= 0.000001 or abs(t1.y_bottom - t2.y_top) <= 0.000001)
        superposition_abscisses = not (t1.x2 <= t2.x1 or t2.x2 <= t1.x1)

        return (meme_abscisse and superposition_ordonnees) or (meme_ordonnee and superposition_abscisses)

    def calculer_distance(self, t1, t2):
        """
        Calcule la distance entre les centres de deux trapezes
        """
        x1, y1 = t1.centre()
        x2, y2 = t2.centre()
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    def segment_coupe_batiment(self, point1, point2):
        """
        Retourne True si le segment entre point1 et point2 traverse un batiment
        """
        for batiment in self.batiments:
            polygone = batiment.points
            if self.segment_coupe_polygone(point1, point2, polygone):
                return True
        return False

    def segment_coupe_polygone(self, point1, point2, polygone):
        """
        Verifie si un segment coupe une arete du polygone
        """
        for i in range(len(polygone)):
            point3 = polygone[i]
            point4 = polygone[(i + 1) % len(polygone)]
            if self.segments_croisent(point1, point2, point3, point4):
                return True
        return False

    def segments_croisent(self, a, b, c, d):
        """
        Determine si les segments [a,b] et [c,d] se croisent
        """
        def test(p1, p2, p3):
            return (p3[1] - p1[1]) * (p2[0] - p1[0]) > (p2[1] - p1[1]) * (p3[0] - p1[0])

        return (test(a, c, d) != test(b, c, d)) and (test(a, b, c) != test(a, b, d))

    def trouver_chemin(self, point_depart, point_arrivee):
        """
        Utilise l'algorithme de Dijkstra pour trouver un chemin entre deux points
        Les centres des trapezes sont utilises comme sommets du graphe
        """
        trapeze_depart = self.trouver_trapeze_contenant(point_depart)
        trapeze_arrivee = self.trouver_trapeze_contenant(point_arrivee)

        distances = {}
        for trapeze in self.trapezes:
            distances[trapeze] = float('inf')
        distances[trapeze_depart] = 0

        predecesseurs = {}
        trapezes_non_visites = self.trapezes.copy()

        while len(trapezes_non_visites) > 0:
            # Trouver le trapeze non visite avec la plus petite distance
            minimum = float('inf')
            trapeze_actuel = None
            for t in trapezes_non_visites:
                if distances[t] < minimum:
                    minimum = distances[t]
                    trapeze_actuel = t

            if trapeze_actuel is None:
                break

            trapezes_non_visites.remove(trapeze_actuel)

            if trapeze_actuel == trapeze_arrivee:
                break

            for voisin, dist in trapeze_actuel.voisins:
                nouvelle_distance = distances[trapeze_actuel] + dist
                if nouvelle_distance < distances[voisin]:
                    distances[voisin] = nouvelle_distance
                    predecesseurs[voisin] = trapeze_actuel

        # Reconstruction du chemin
        chemin = []
        courant = trapeze_arrivee
        while courant in predecesseurs:
            chemin.append(courant.centre())
            courant = predecesseurs[courant]
        chemin.append(trapeze_depart.centre())
        chemin.reverse()

        # Ajouter les points de depart et d'arrivee reels
        chemin.insert(0, point_depart)
        chemin.append(point_arrivee)

        return chemin

    def trouver_trapeze_contenant(self, point):
        """
        Retourne le trapeze qui contient un point donne
        """
        x, y = point
        for trapeze in self.trapezes:
            if trapeze.x1 <= x <= trapeze.x2 and trapeze.y_bottom <= y <= trapeze.y_top:
                return trapeze
        raise ValueError("Point hors de la carte")
