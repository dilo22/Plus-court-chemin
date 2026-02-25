Projet - Recherche de plus court chemin dans une carte trapézoidale
Étudiant : HIBA Hedil
Date de rendu : 14 mai 2025

Contenu
--------------------
L'archive contient l'ensemble des fichiers sources Python :
main.py
batiment.py
carte.py
graphe.py
affichage.py
trapeze.py
chargeurcadastre.py

Travail effectué
-------------------------------
Le projet consiste à :
- Charger un fichier JSON contenant les données des bâtiments 
- Calculer l’enveloppe convexe de chaque bâtiment
- Générer une subdivision trapézoïdale de l’espace libre entre les bâtiments
- Construire un graphe entre les zones libres
- Permettre à l’utilisateur de cliquer deux fois sur la carte pour définir un point de départ et un point d’arrivée
- Calculer et afficher le plus court chemin évitant les bâtiments

Utilisation 
------------
1. Lancer main.py (temps d'attente estimé à 18s)
2. Cliquer deux fois sur le plan pour choisir un point de départ et un point d’arrivée
3. Le plus court chemin s’affiche en rouge avec des flèches

Problémes rencontrés
---------------------
- J'ai rencontré des difficultés avec la génération des lignes verticales (scan lines). Leur nombre est trop élevé, et certaines d'entre elles traversent des bâtiments, ce qui fausse la subdivision trapézoïdale. J’ai tenté à plusieurs reprises de corriger ce problème en retravaillant la détection d'intersections, sans succès complet.

- Concernant le calcul du plus court chemin, ce n’est pas vraiment le **plus court chemin optimal**. Le chemin peut contourner les bâtiments de façon imprécise, notamment à cause de la structure du graphe ou des trapèzes mal connectés. Là encore, j’ai essayé de corriger cette partie plusieurs fois, sans parvenir à une solution totalement fiable.

Finalement, après de nombreuses tentatives et ajustements, je me suis appuyé sur la **dernière version du projet**, qui reste **plus ou moins fonctionnelle** même si elle comporte encore ces limites.

Remarque personnelle
---------------------
Je tiens à signaler que, malgré les indications selon lesquelles ce projet "ne pèserait pas beaucoup dans l’évaluation finale du module", il m’a demandé **bien plus de temps** que la révision 
de toutes les autres matières réunies.
Je n’ai jamais eu un "mini-projet" aussi complexe.
C’est un projet exigeant et formateur, mais qui m’a clairement mobilisé bien au-delà de ce que j’avais anticipé.

