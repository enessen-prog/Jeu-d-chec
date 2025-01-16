class MaListe:
    def __init__(self):
        # Création d'une liste de listes représentant l'échiquier vide
        self.echiquier = self.creer_liste(8, 8, "")

    def creer_liste(self, lignes, colonnes, valeur):
        # Crée une liste de listes de taille (lignes x colonnes) initialisée avec 'valeur'
        liste = []
        for _ in range(lignes):
            ligne = []
            for _ in range(colonnes):
                ligne += [valeur]  # Utilise la concaténation pour simuler append
            liste += [ligne]
        return liste
    

    def initialiser_echiquier(self):
        pieces_blanches = ["T", "C", "F", "D", "R", "F", "C", "T"]
        pieces_noires = ["t", "c", "f", "d", "r", "f", "c", "t"]

        self.echiquier[0] = pieces_blanches
        self.echiquier[1] = ["P"] * 8
        self.echiquier[6] = ["p"] * 8
        self.echiquier[7] = pieces_noires

    def copier_liste(self, lst):
        # Crée une copie d'une liste
        copie = []
        for element in lst:
            copie += [element]
        return copie

    def afficher(self):
        # Affiche l'échiquier
        for ligne in self.echiquier:
            print(" | ".join(str(p) if p else "." for p in ligne))
            print("-" * 33)

    def get_piece(self, x, y):
        return self.echiquier[x][y]

    def set_piece(self, x, y, piece):
        self.echiquier[x][y] = piece

