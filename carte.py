from trapeze import Trapeze
from batiment import Batiment

class CarteTrapezoidale:
    def __init__(self, liste_batiments):
        # Initialise la carte avec une liste de batiments
        self.batiments = liste_batiments
        self.sommets = self.extraire_sommets()
        self.calculer_limites()

    def calculer_limites(self):
        # Calcule les limites min et max en x et y pour l'ensemble des batiments
        liste_x = []
        liste_y = []
        for batiment in self.batiments:
            for x, y in batiment.points:
                liste_x.append(x)
                liste_y.append(y)
        self.min_x, self.max_x = min(liste_x), max(liste_x)
        self.min_y, self.max_y = min(liste_y), max(liste_y)

    def extraire_sommets(self):
        # Recupere tous les sommets des batiments sans doublons
        liste_points = []
        for batiment in self.batiments:
            for point in batiment.points:
                if point not in liste_points:
                    liste_points.append(point)

        # Tri par ordre croissant de x puis y
        for i in range(len(liste_points)):
            for j in range(i + 1, len(liste_points)):
                x1, y1 = liste_points[i]
                x2, y2 = liste_points[j]
                if x1 > x2 or (x1 == x2 and y1 > y2):
                    liste_points[i], liste_points[j] = liste_points[j], liste_points[i]

        return liste_points


    def generer_lignes_tronquees(self, valeur_min_y, valeur_max_y):
        """
        Genere les segments verticaux
        """ 
        abscisses_sans_doublons = []
        for sommet in self.sommets:
            x = sommet[0]
            if x not in abscisses_sans_doublons:
                abscisses_sans_doublons.append(x)

        # Tri des abscisses
        for i in range(len(abscisses_sans_doublons)):
            for j in range(i + 1, len(abscisses_sans_doublons)):
                if abscisses_sans_doublons[i] > abscisses_sans_doublons[j]:
                    abscisses_sans_doublons[i], abscisses_sans_doublons[j] = abscisses_sans_doublons[j], abscisses_sans_doublons[i]

        abscisses = abscisses_sans_doublons

        lignes_tronquees = []

        for abscisse in abscisses:
            intersections_y = []
            for batiment in self.batiments:
                intersections_y += self.intersection_segment_vertical(batiment.enveloppe, abscisse)

            intersections_y = [y for y in intersections_y if valeur_min_y <= y <= valeur_max_y] + [valeur_min_y, valeur_max_y]
            intersections_sans_doublons = []
            for valeur in intersections_y:
                if valeur not in intersections_sans_doublons:
                    intersections_sans_doublons.append(valeur)

            for i in range(len(intersections_sans_doublons)):
                for j in range(i + 1, len(intersections_sans_doublons)):
                    if intersections_sans_doublons[i] > intersections_sans_doublons[j]:
                        intersections_sans_doublons[i], intersections_sans_doublons[j] = intersections_sans_doublons[j], intersections_sans_doublons[i]

            intersections_y = intersections_sans_doublons


            for i in range(len(intersections_y) - 1):
                y1 = intersections_y[i]
                y2 = intersections_y[i + 1]
                y_milieu = (y1 + y2) / 2

                dans_un_batiment = any(
                    self.point_dans_polygone((abscisse, y_milieu), batiment.enveloppe)
                    for batiment in self.batiments
                )
                if not dans_un_batiment:
                    lignes_tronquees.append(((abscisse, y1), (abscisse, y2)))

        return lignes_tronquees

    def point_dans_polygone(self, point, polygone):
        """
        Determine si un point est a l'interieur d'un polygone
        """
        x, y = point
        nombre_sommets = len(polygone)
        interieur = False

        for i in range(nombre_sommets):
            xi, yi = polygone[i]
            xj, yj = polygone[(i + 1) % nombre_sommets]

            if (yi > y) != (yj > y):
                x_intersection = (xj - xi) * (y - yi) / (yj - yi + 1e-10) + xi
                if x < x_intersection:
                    interieur = not interieur

        return interieur

    def intersection_segment_vertical(self, polygone, x):
        """
        Calcule les intersections entre un segment vertical et un polygone
        """
        liste_intersections = []
        for i in range(len(polygone)):
            (x1, y1) = polygone[i]
            (x2, y2) = polygone[(i + 1) % len(polygone)]
            if (x1 -  x) * (x2 - x) <= 0 and x1 != x2:
                t = (x - x1) / (x2 - x1)
                y = y1 + t * (y2 - y1)
                liste_intersections.append(y)
        return liste_intersections

    def point_dans_batiment(self, point):
        """ 
        Verifie si un point se trouve a l'interieur de l'enveloppe d'un batiment
        """
        for batiment in self.batiments:
            if self.point_dans_polygone(point, batiment.enveloppe):
                return True
        return False

    def generer_trapezes(self, liste_abscisses):
        """
        Genere des trapezes pour les zones non occupees par les batiments
        """
        liste_trapezes = []
        abscisses_sans_doublons = []
        for valeur in liste_abscisses:
            if valeur not in abscisses_sans_doublons:
                abscisses_sans_doublons.append(valeur)

        for i in range(len(abscisses_sans_doublons)):
            for j in range(i + 1, len(abscisses_sans_doublons)):
                if abscisses_sans_doublons[i] > abscisses_sans_doublons[j]:
                    abscisses_sans_doublons[i], abscisses_sans_doublons[j] = abscisses_sans_doublons[j], abscisses_sans_doublons[i]

        liste_abscisses = abscisses_sans_doublons


        for i in range(len(liste_abscisses) - 1):
            x1 = liste_abscisses[i]
            x2 = liste_abscisses[i + 1]
            segments_occupees = []

            for batiment in self.batiments:
                liste_x = [point[0] for point in batiment.enveloppe]
                liste_y = [point[1] for point in batiment.enveloppe]
                min_x_batiment, max_x_batiment = min(liste_x), max(liste_x)
                min_y_batiment, max_y_batiment = min(liste_y), max(liste_y)

                if min_x_batiment < x2 and max_x_batiment > x1:
                    segments_occupees.append((min_y_batiment, max_y_batiment))

            segments_occupees.sort()
            segments_fusionnes = []
            for segment in segments_occupees:
                if not segments_fusionnes or segment[0] > segments_fusionnes[-1][1]:
                    segments_fusionnes.append(list(segment))
                else:
                    segments_fusionnes[-1][1] = max(segments_fusionnes[-1][1], segment[1])

            courant_y = self.min_y
            for segment in segments_fusionnes:
                if segment[0] > courant_y:
                    liste_trapezes.append(Trapeze(x1, courant_y, x2, segment[0]))
                courant_y = max(courant_y, segment[1])

            if courant_y < self.max_y:
                liste_trapezes.append(Trapeze(x1, courant_y, x2, self.max_y))

        return liste_trapezes
