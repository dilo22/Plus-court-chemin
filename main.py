import os
from chargeurcadastre import ChargeurCadastre
from batiment import Batiment
from carte import CarteTrapezoidale
from affichage import AfficheurInteractif
from graphe import GrapheTrapezes

def charger_batiments(fichier):
    """
    Charge les batiments depuis un fichier JSON
    On garde uniquement ceux dont l'indice est entre 5900 et 6200 (sauf 6194 et 6195)
    """
    chargeur = ChargeurCadastre(fichier)
    donnees = chargeur.charger()
    liste_batiments = []

    for indice, element in enumerate(donnees['features']):
        if 5900 <= indice <= 6200 and indice not in (6194, 6195):
            geometrie = element['geometry']
            if geometrie['type'] == 'Polygon':
                liste_batiments.append(Batiment(geometrie['coordinates'][0]))
            elif geometrie['type'] == 'MultiPolygon':
                for polygone in geometrie['coordinates']:
                    liste_batiments.append(Batiment(polygone[0]))

    return liste_batiments

def trier_sans_doublons(liste_valeurs):
    """
    Enleve les doublons et trie la liste sans utiliser set ni sorted
    """
    valeurs_uniques = []
    for valeur in liste_valeurs:
        if valeur not in valeurs_uniques:
            valeurs_uniques.append(valeur)
    # Tri manuel
    for i in range(len(valeurs_uniques)):
        for j in range(i + 1, len(valeurs_uniques)):
            if valeurs_uniques[i] > valeurs_uniques[j]:
                valeurs_uniques[i], valeurs_uniques[j] = valeurs_uniques[j], valeurs_uniques[i]
    return valeurs_uniques

def main():
    # Chargement des donnees du cadastre
    chemin_fichier = os.path.join(os.path.dirname(__file__), 'cadastre-83062-batiments.json')
    batiments = charger_batiments(chemin_fichier)

    # Creation de la carte trapezoidale
    carte = CarteTrapezoidale(batiments)

    # Lignes verticales et trapezes
    lignes_verticales = carte.generer_lignes_tronquees(carte.min_y, carte.max_y)

    liste_abscisses = []
    for (x, _), _ in lignes_verticales:
        if x not in liste_abscisses:
            liste_abscisses.append(x)
    # Tri manuel des abscisses
    for i in range(len(liste_abscisses)):
        for j in range(i + 1, len(liste_abscisses)):
            if liste_abscisses[i] > liste_abscisses[j]:
                liste_abscisses[i], liste_abscisses[j] = liste_abscisses[j], liste_abscisses[i]

    trapezes = carte.generer_trapezes(liste_abscisses)

    # Creation du graphe pour le calcul de chemin
    graphe = GrapheTrapezes(trapezes, batiments)

    # Affichage interactif
    vue = AfficheurInteractif(batiments, carte, graphe)

    vue.lignes_verticales = lignes_verticales
    vue.trapezes = trapezes
    vue.chemin_affiche = None

    vue.afficher(
        afficher_rectangles=True,
        lignes_verticales=lignes_verticales,
        trapezes=trapezes
    )

if __name__ == '__main__':
    main()
