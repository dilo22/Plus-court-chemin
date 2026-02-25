class Batiment:
    def __init__(self, liste_points):
        # Initialisation du batiment avec une liste de points 
        self.points = [tuple(point) for point in liste_points]
        self.enveloppe = self.calcul_enveloppe()

    def calcul_enveloppe(self):
        # Trie les points et supprime les doublons
        points_tries = sorted(set(self.points))

        # Si le nombre de points est insuffisant on fait rein
        if len(points_tries) <= 2:
            return points_tries

        # Fonction pour calculer l'orientation de trois points
        def orientation(point1, point2, point3):
            return (point2[0] - point1[0]) * (point3[1] - point1[1]) - (point2[1] - point1[1]) * (point3[0] - point1[0])

        enveloppe_inferieure = []
        for point in points_tries:
            # Supprime les derniers points si l'orientation ne permet pas de former une enveloppe convexe
            while len(enveloppe_inferieure) >= 2 and orientation(enveloppe_inferieure[-2], enveloppe_inferieure[-1], point) <= 0:
                enveloppe_inferieure.pop()
            enveloppe_inferieure.append(point)

        enveloppe_superieure = []
        for point in reversed(points_tries):
            while len(enveloppe_superieure) >= 2 and orientation(enveloppe_superieure[-2], enveloppe_superieure[-1], point) <= 0:
                enveloppe_superieure.pop()
            enveloppe_superieure.append(point)

        #on supprime les doublons aux extremites
        return enveloppe_inferieure[:-1] + enveloppe_superieure[:-1]
