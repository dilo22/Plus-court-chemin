class Trapeze:
    def __init__(self, abscisse_gauche, ordonnee_bas, abscisse_droite, ordonnee_haut):
        self.x1 = abscisse_gauche
        self.y_bottom = ordonnee_bas
        self.x2 = abscisse_droite
        self.y_top = ordonnee_haut

        self.voisins = []

    def centre(self):
        # Retourne le centre du trapeze
        x_centre = (self.x1 + self.x2) / 2
        y_centre = (self.y_bottom + self.y_top) / 2
        return (x_centre, y_centre)
