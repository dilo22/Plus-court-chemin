import json

class ChargeurCadastre:
    def __init__(self, chemin_fichier):
        self.chemin_fichier = chemin_fichier

    def charger(self):
        with open(self.chemin_fichier, 'r') as fichier:
            donnees = json.load(fichier)
        return donnees
    

