#Comment lancer le projet :

Pour utiliser le projet il faudra déja telecharger tout les fichiers(ne pas oublier le fichier des images, et utiliser la meme arboraissance pour ne pas avoir de bug).

Le fichier pour lancer l'application se lance de ihmechec.py, et on aura l'application qui s'affiche.
Si il y a des erreurs c'est qu'il faudra compilé les autres fichiers tour a tour aussi mais normalement cela n'arrivera pas.

normalement il n'y aura pas besoin de faire d'installer des choses du terminal, pour ma part je n'en ai pas installer, il faudra veiller a bien faire gaffe aux import.

#Apres le lancement du projets:

Apres le lancement du projet on peut voir s'afficher le jeu comme montrer dans le rendu du projet :l'echequier, a droite la liste des coups cliquable, en bas de la liste deux boutons, un affichage pour le nombre de recommandation restant, et un affichage pour les tours entre l'echequier et la liste.

#Pour jouer:

Comme un jeu d'echec classic vous jouer aux echecs en cliquand une fois sur une piece (qui sera contourner en vert si il séléctionner), et un clique sur la case que vous voudrez le deplacer(il faudra connaitre le deplacement de chacune des pieces pour jouer car on ne peut pas deplacer chaque piece n'importe comment)

De plus nous avons un systeme d'historique de coups joué, on peut interagir avec en cliquant sur un coups, et nous pouvons revenir a l'etat normal de l'echequier soit en selectionnant le coups qui est placer au plus bas de la liste soit en utilisant le bouton revenir a l'etat actuel.

Ensuite nous avons un systeme de gestion de tours pour savoir a qui est le tour pour jouer(un joueur ne peut pas jouer deuc fois de suite).

Puis nous avons en haut a gauche le bouton Options qui nous ouvre un onglets de redemarage de partie pour redemarrer la partie.

Pour gagner un jeu d'echec il faut que notre adversaire soit en echec et mat, mon jeu verifie cela, quand un joueur gagne une notification s'affiche pour dire qu'on a gagné(vous pouvez tester cette fonctionnalité rapidement en utilisant le mat du berger).

Enfin nous avons le systeme de recommandation de coups expliquer précedement dans le rendu du projet, quand nous utilisons le boutton le systeme se déclanche, et quand il se déclanche on peut voir une decrementation dans le texte juste en dessous. Nous avons le droit a 3 clique maximum, si nous cliquons trois fois a la suite alors que le systeme est activé sa en enléve quand meme.

#Fichier test

Ce fichier est fait pour le jour de test des structures de données pour prouver qu'elle fonctionne bien, pour l'utiliser nous avons juste a compiler et executer le fichier, tous s'affichera dans le terminal.