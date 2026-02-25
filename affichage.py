import tkinter as tk

class AfficheurBatiments:
    def __init__(self, liste_batiments, carte=None, largeur=1000, hauteur=720):
        self.batiments = liste_batiments
        self.carte = carte
        self.largeur = largeur
        self.hauteur = hauteur

        self.echelle = 1.0
        self.decalage_x = 0
        self.decalage_y = 0
        self.options_affichage = {}

        self.fenetre = tk.Tk()
        self.fenetre.title("Plus court chemin")
        self.zone_dessin = tk.Canvas(self.fenetre, width=self.largeur, height=self.hauteur, bg='white')
        self.zone_dessin.pack()

        self.zone_dessin.bind("<Control-MouseWheel>", self.evenement_zoom)
        tk.Button(self.fenetre, text="Fermer", command=self.fenetre.destroy).pack(side=tk.BOTTOM)

    def transformer(self, x, y):
        # Transforme les coordonnees reelles en coordonnees ecran
        if self.carte:
            min_x, max_x = self.carte.min_x, self.carte.max_x
            min_y, max_y = self.carte.min_y, self.carte.max_y
        else:
            toutes_x = [x for batiment in self.batiments for (x, _) in batiment.points]
            toutes_y = [y for batiment in self.batiments for (_, y) in batiment.points]
            min_x, max_x = min(toutes_x), max(toutes_x)
            min_y, max_y = min(toutes_y), max(toutes_y)

        x_ecran = (x - min_x) / (max_x - min_x) * self.largeur
        y_ecran = self.hauteur - ((y - min_y) / (max_y - min_y) * self.hauteur)

        x_ecran = x_ecran * self.echelle + self.decalage_x
        y_ecran = y_ecran * self.echelle + self.decalage_y

        return x_ecran, y_ecran

    def evenement_zoom(self, evenement):
        # Gere le zoom avec la molette
        facteur = 1.1 if evenement.delta > 0 else 0.9
        self.echelle *= facteur

        x = self.zone_dessin.canvasx(evenement.x)
        y = self.zone_dessin.canvasy(evenement.y)
        self.decalage_x = x - facteur * (x - self.decalage_x)
        self.decalage_y = y - facteur * (y - self.decalage_y)

        self.zone_dessin.delete("all")
        self.afficher(**self.options_affichage)

    def afficher_chemin(self, chemin):
        if not chemin:
            return
        points_ecran = [self.transformer(x, y) for x, y in chemin]
        self.zone_dessin.create_line(points_ecran, fill="red", width=3, arrow=tk.LAST)
        if len(points_ecran) >= 2:
            self.zone_dessin.create_oval(points_ecran[0][0]-5, points_ecran[0][1]-5,
                                         points_ecran[0][0]+5, points_ecran[0][1]+5,
                                         fill="green", outline="black")
            self.zone_dessin.create_oval(points_ecran[-1][0]-5, points_ecran[-1][1]-5,
                                         points_ecran[-1][0]+5, points_ecran[-1][1]+5,
                                         fill="red", outline="black")

    def afficher(self, afficher_rectangles=True, lignes_verticales=None, trapezes=None, chemin=None, afficher_trapezes=False):
        # Affiche les batiments, lignes, trapezes et chemin
        self.options_affichage = {
            'afficher_rectangles': afficher_rectangles,
            'lignes_verticales': lignes_verticales,
            'trapezes': trapezes,
            'chemin': chemin,
            'afficher_trapezes': afficher_trapezes
        }

        styles = {
            'batiments': {'outline': 'black', 'fill': '#cccccc', 'width': 1},
            'rectangles': {'outline': 'red', 'dash': (2, 2), 'fill': '', 'width': 1},
            'lignes': {'fill': 'blue', 'dash': (3, 3), 'width': 1},
            'trapezes': {'outline': '#00aa00', 'fill': '', 'width': 1, 'dash': (3, 2)},
            'chemin': {'fill': 'red', 'width': 3}
        }

        for batiment in self.batiments:
            coordonnees = [self.transformer(x, y) for x, y in batiment.points]
            self.zone_dessin.create_polygon(coordonnees, **styles['batiments'])
            if afficher_rectangles:
                enveloppe = batiment.enveloppe
                coord_enveloppe = [self.transformer(x, y) for (x, y) in enveloppe]
                self.zone_dessin.create_polygon(coord_enveloppe, **styles['rectangles'])

        if lignes_verticales:
            for (x1, y1), (x2, y2) in lignes_verticales:
                if abs(x1 - x2) < 1e-8:
                    x1s, y1s = self.transformer(x1, y1)
                    x2s, y2s = self.transformer(x2, y2)
                    self.zone_dessin.create_line(x1s, y1s, x2s, y2s, **styles['lignes'])

        if afficher_trapezes and trapezes:
            for trapeze in trapezes:
                points = [
                    self.transformer(trapeze.x1, trapeze.y_bottom),
                    self.transformer(trapeze.x2, trapeze.y_bottom),
                    self.transformer(trapeze.x2, trapeze.y_top),
                    self.transformer(trapeze.x1, trapeze.y_top)
                ]
                self.zone_dessin.create_polygon(points, **styles['trapezes'])

        if chemin:
            self.afficher_chemin(chemin)

        self.fenetre.mainloop()


class AfficheurInteractif(AfficheurBatiments):
    def __init__(self, liste_batiments, carte, graphe):
        super().__init__(liste_batiments, carte)
        self.graphe = graphe
        self.points_selectionnes = []
        self.chemin_affiche = None
        self.zone_dessin.bind("<Button-1>", self.evenement_clic)

    def evenement_clic(self, evenement):
        # Conversion des coordonnees ecran en coordonnees reelles
        x = self.carte.min_x + (evenement.x / self.largeur) * (self.carte.max_x - self.carte.min_x)
        y = self.carte.max_y - (evenement.y / self.hauteur) * (self.carte.max_y - self.carte.min_y)

        self.points_selectionnes.append((x, y))

        x_ecran, y_ecran = self.transformer(x, y)
        couleur = "green" if len(self.points_selectionnes) == 1 else "red"
        self.zone_dessin.create_oval(x_ecran - 5, y_ecran - 5, x_ecran + 5, y_ecran + 5, fill=couleur, outline='black')

        if len(self.points_selectionnes) == 2:
            self.calculer_chemin()
            self.points_selectionnes = []

    def calculer_chemin(self):
        depart, arrivee = self.points_selectionnes
        try:
            if self.chemin_affiche:
                self.zone_dessin.delete(self.chemin_affiche)
            chemin = self.graphe.trouver_chemin(depart, arrivee)
            points_ecran = [self.transformer(x, y) for x, y in chemin]
            self.chemin_affiche = self.zone_dessin.create_line(points_ecran, fill='red', width=3, arrow=tk.LAST)
        except Exception as erreur:
            self.zone_dessin.create_text(100, 20, text="Erreur : " + str(erreur), fill="red", anchor=tk.NW)
