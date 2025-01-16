from Arbre import ArbreBinaireRecherche
from pile import Pile
from ma_liste import MaListe
from file import File

# Test de la classe Noeud et ArbreBinaireRecherche
def test_arbre_binaire():
    print("Test de la classe Noeud et ArbreBinaireRecherche")

    # Création d'un arbre binaire de recherche
    arbre = ArbreBinaireRecherche()

    # Insertion de valeurs dans l'arbre
    print("Insertion des valeurs dans l'arbre : 10, 5, 15, 2, 7")
    arbre.inserer(10)
    arbre.inserer(5)
    arbre.inserer(15)
    arbre.inserer(2)
    arbre.inserer(7)

    # Recherche de valeurs dans l'arbre
    print("Recherche de la valeur 7 : ", arbre.chercher(7))  # Devrait retourner True
    print("Recherche de la valeur 12 : ", arbre.chercher(12))  # Devrait retourner False

    # Parcours infixe de l'arbre
    valeurs = arbre.parcourir_infixe()
    print("Parcours infixe de l'arbre : ", valeurs)  # Devrait afficher [2, 5, 7, 10, 15]


# Test de la classe File
def test_file():
    print("\nTest de la classe File")

    # Création d'une file
    file = File()

    # Ajout d'éléments dans la file
    print("Ajout des joueurs dans la file : Alice, Bob, Charlie")
    file.ajouter("Alice")
    file.ajouter("Bob")
    file.ajouter("Charlie")

    # Retrait d'un élément de la file
    print("Retrait du premier joueur de la file : ", file.retirer())  # Devrait retirer Alice
    print("Retrait du prochain joueur de la file : ", file.retirer())  # Devrait retirer Bob

    # Vérification du prochain joueur
    print("Prochain joueur dans la file : ", file.prochain())  # Devrait afficher Charlie

    # Vérification si la file est vide
    print("La file est-elle vide ? ", file.est_vide())  # Devrait retourner False


# Test de la classe MaListe
def test_ma_liste():
    print("\nTest de la classe MaListe")

    # Création d'une liste de listes (par exemple une matrice 3x3)
    ma_liste = MaListe()

    # Initialisation de la liste avec des valeurs par défaut
    ma_liste.echiquier = ma_liste.creer_liste(3, 3, 0)  # Crée une matrice 3x3 initialisée avec des 0

    # Affichage de la liste
    print("Affichage de la liste : ")
    ma_liste.afficher()  # Affiche la matrice 3x3 remplie de 0

    # Récupération d'une valeur dans la liste
    print("Valeur en position (0, 0) : ", ma_liste.get_piece(0, 0))  # Devrait afficher 0
    print("Valeur en position (2, 2) : ", ma_liste.get_piece(2, 2))  # Devrait afficher 0

    # Modification de la valeur dans la liste
    ma_liste.set_piece(0, 0, 5)  # Remplacer le 0 par 5 en position (0, 0)
    print("Valeur modifiée en position (0, 0) : ", ma_liste.get_piece(0, 0))  # Devrait afficher 5

    # Modification d'une autre valeur dans la liste
    ma_liste.set_piece(1, 1, 8)  # Remplacer le 0 par 8 en position (1, 1)
    print("Valeur modifiée en position (1, 1) : ", ma_liste.get_piece(1, 1))  # Devrait afficher 8

    # Affichage après modifications
    print("Affichage après modifications : ")
    ma_liste.afficher()  # Affiche la matrice avec les valeurs modifiées

# Test de la classe Pile
def test_pile():
    print("\nTest de la classe Pile")

    # Création d'une pile
    pile = Pile()

    # Empilement de coups
    print("Empilement des coups : Coup1, Coup2, Coup3")
    pile.empiler("Coup1")
    pile.empiler("Coup2")
    pile.empiler("Coup3")

    # Dépilement d'un coup
    print("Dépilement d'un coup : ", pile.depiler())  # Devrait afficher 'Coup3'

    # Vérification du dernier coup
    print("Dernier coup empilé : ", pile.dernier_coup())  # Devrait afficher 'Coup2'

    # Vérification si la pile est vide
    print("La pile est-elle vide ? ", pile.est_vide())  # Devrait retourner False

    # Dépiler tous les éléments restants
    print("Dépilement des coups restants :")
    print(pile.depiler())  # Devrait afficher 'Coup2'
    print(pile.depiler())  # Devrait afficher 'Coup1'

    # Vérification si la pile est vide après avoir tout dépilé
    print("La pile est-elle vide après tout dépilé ? ", pile.est_vide())  # Devrait retourner True


# Exécution des tests
def run_tests():
    test_arbre_binaire()
    test_file()
    test_ma_liste()
    test_pile()


# Appel de la fonction pour lancer les tests
run_tests()
