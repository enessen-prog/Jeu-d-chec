
import pile
import file
import ma_liste
from Arbre import ArbreBinaireRecherche
import tkinter as tk
from tkinter import messagebox


class JeuEchec:
    def __init__(self):
        self.echiquier = ma_liste.MaListe()
        self.pile_coups = pile.Pile()
        self.file_joueurs = file.File()


        # Initialisation de l'échiquier et des joueurs
        self.echiquier.initialiser_echiquier()
        self.file_joueurs.ajouter("Blanc")
        self.file_joueurs.ajouter("Noir")
        
    def jouer_coup(self, depart, arrivee):
        """Version améliorée de jouer_coup qui vérifie l'échec"""
        piece = self.echiquier.get_piece(depart[0], depart[1])
        cible = self.echiquier.get_piece(arrivee[0], arrivee[1])
        
        if not self.valider_mouvement(piece, depart, arrivee, cible):
            print("Mouvement invalide !")
            return False

        # Simuler le coup pour vérifier si le roi serait en échec
        couleur = "Blanc" if piece.isupper() else "Noir"
        sauvegarde = self.simuler_coup(depart, arrivee)
        if self.est_en_echec(couleur):
            self.annuler_coup_simule(sauvegarde)
            print("Ce coup mettrait ou laisserait votre roi en échec!")
            return False
            
        # Si tout est valide, jouer le coup réellement
        self.pile_coups.empiler({
            "piece": piece,
            "depart": depart,
            "arrivee": arrivee,
            "capture": cible,
        })
        
        # Le coup a déjà été joué par la simulation
        if piece.upper() == "P" and (arrivee[0] == 0 or arrivee[0] == 7):
            self.promouvoir_pion(arrivee)

        self.file_joueurs.retirer()
        
        # Vérifier l'échec et mat pour l'adversaire
        couleur_adverse = "Noir" if couleur == "Blanc" else "Blanc"
        if self.est_en_echec(couleur_adverse):
            print("Échec!")
            if self.est_en_echec_et_mat(couleur_adverse):
                print("Échec et mat!")
        
        return True
    
    def valider_mouvement(self, piece, depart, arrivee, cible):
        """Version améliorée de la validation des mouvements"""

        if not piece:
            return False

        # Vérifications de base
        if not (0 <= depart[0] < 8 and 0 <= depart[1] < 8 and 0 <= arrivee[0] < 8 and 0 <= arrivee[1] < 8):
            return False

        # Vérifier que la pièce appartient au joueur courant (sauf pour les simulations)
        joueur_courant = self.file_joueurs.prochain() if hasattr(self, 'file_joueurs') else None
        if joueur_courant:
            if (joueur_courant == "Blanc" and piece.islower()) or \
               (joueur_courant == "Noir" and piece.isupper()):
                return False

        # Vérifie si la cible est une pièce de la même couleur
        if cible and (cible.isupper() == piece.isupper()):
            return False
        
        # Validation spécifique pour chaque type de pièce
        dx, dy = arrivee[0] - depart[0], arrivee[1] - depart[1]
        
        if piece.upper() == "P":
            return self.valider_pion(piece, depart, arrivee, dx, dy, cible)
        elif piece.upper() == "T":
            return self.valider_tour(depart, arrivee)
        elif piece.upper() == "C":
            return abs(dx) * abs(dy) == 2
        elif piece.upper() == "F":
            return abs(dx) == abs(dy) and self.chemin_libre(depart, arrivee)
        elif piece.upper() == "D":
            return (abs(dx) == abs(dy) or dx == 0 or dy == 0) and self.chemin_libre(depart, arrivee)
        elif piece.upper() == "R":
            return self.valider_roi_avec_echec(piece, depart, arrivee, dx, dy)
            
        return False

    def valider_pion(self, piece, depart, arrivee, dx, dy, cible):
        print(f"Déplacement du pion : {piece} de {depart} à {arrivee}")
        print(f"dx: {dx}, dy: {dy}, cible: {cible}")

        # Vérification pour le pion blanc
        if piece == "P":  # Pion blanc
            # Mouvement de deux cases à partir de la position initiale
            if depart[0] == 1 and dx == 2 and dy == 0 and not cible and \
            not self.echiquier.get_piece(depart[0] + 1, depart[1]) and \
            not self.echiquier.get_piece(depart[0] + 2, depart[1]):
                print("Mouvement valide : avancer de deux cases")
                return True

            # Mouvement d'une case vers l'avant
            if dx == 1 and dy == 0 and not cible:
                print("Mouvement valide : avancer d'une case")
                return True

            # Capture en diagonale
            if dx == 1 and abs(dy) == 1 and cible and cible.islower():
                print("Mouvement valide : capture diagonale")
                return True

        # Vérification pour le pion noir
        if piece == "p":  # Pion noir
            # Mouvement de deux cases à partir de la position initiale
            if depart[0] == 6 and dx == -2 and dy == 0 and not cible and \
            not self.echiquier.get_piece(depart[0] - 1, depart[1]) and \
            not self.echiquier.get_piece(depart[0] - 2, depart[1]):
                print("Mouvement valide : avancer de deux cases")
                return True

            # Mouvement d'une case vers l'avant
            if dx == -1 and dy == 0 and not cible:
                print("Mouvement valide : avancer d'une case")
                return True

            # Capture en diagonale
            if dx == -1 and abs(dy) == 1 and cible and cible.isupper():
                print("Mouvement valide : capture diagonale")
                return True

        # Si aucun mouvement valide n'a été trouvé
        print("Mouvement invalide pour le pion")
        return False

        
    def chemin_libre(self, depart, arrivee):
        """Vérifie si le chemin entre deux cases est libre."""
        dx, dy = arrivee[0] - depart[0], arrivee[1] - depart[1]
        step_x = dx // abs(dx) if dx != 0 else 0
        step_y = dy // abs(dy) if dy != 0 else 0

        x, y = depart[0] + step_x, depart[1] + step_y
        while (x, y) != arrivee:
            if self.echiquier.get_piece(x, y):
                return False
            x += step_x
            y += step_y
        return True

    def valider_tour(self, depart, arrivee):
        """Valide les mouvements de la tour."""
        dx, dy = arrivee[0] - depart[0], arrivee[1] - depart[1]
        return (dx == 0 or dy == 0) and self.chemin_libre(depart, arrivee)

    def valider_fou(self, depart, arrivee):
        """Valide les mouvements du fou."""
        dx, dy = arrivee[0] - depart[0], arrivee[1] - depart[1]
        return abs(dx) == abs(dy) and self.chemin_libre(depart, arrivee)

   
    def valider_dame(self, depart, arrivee):
        """Valide les mouvements de la dame."""
        return self.valider_tour(depart, arrivee) or self.valider_fou(depart, arrivee)

   
    def valider_roi(self, depart, arrivee):
        """Valide les mouvements du roi."""
        dx, dy = abs(arrivee[0] - depart[0]), abs(arrivee[1] - depart[1])
        return dx <= 1 and dy <= 1

    def promouvoir_pion(self, position):
        """Promouvoir un pion avec une fenêtre Tkinter"""
        piece = self.echiquier.get_piece(position[0], position[1])

        # Vérifier la couleur du pion
        if piece.isupper():  # Pion blanc
            couleur = "Blanc"
        else:  # Pion noir
            couleur = "Noir"

        # Créer la fenêtre principale Tkinter
        root = tk.Tk()
        root.title(f"Promotion du pion {couleur}")

        # Fonction pour gérer la promotion et fermer la fenêtre
        def promotion(choix):
            if couleur == "Noir":
                choix = choix.lower()  # La pièce promue sera en minuscule pour le noir
            self.echiquier.set_piece(position[0], position[1], choix)
            root.destroy()  # Fermer la fenêtre après la sélection

        # Créer les boutons pour les différentes pièces
        bouton_dame = tk.Button(root, text="Dame", command=lambda: promotion('D'))
        bouton_tour = tk.Button(root, text="Tour", command=lambda: promotion('T'))
        bouton_fou = tk.Button(root, text="Fou", command=lambda: promotion('F'))
        bouton_cavalier = tk.Button(root, text="Cavalier", command=lambda: promotion('C'))

        # Placer les boutons dans la fenêtre
        bouton_dame.pack(pady=5)
        bouton_tour.pack(pady=5)
        bouton_fou.pack(pady=5)
        bouton_cavalier.pack(pady=5)

        # Lancer la fenêtre Tkinter
        root.mainloop()


    def simuler_coup(self, depart, arrivee):
        """Simule un coup et retourne les informations nécessaires pour l'annuler"""
        piece = self.echiquier.get_piece(depart[0], depart[1])
        cible = self.echiquier.get_piece(arrivee[0], arrivee[1])
        
        # Sauvegarder l'état avant le coup
        sauvegarde = {
            "piece": piece,
            "depart": depart,
            "arrivee": arrivee,
            "cible": cible
        }
        
        # Simuler le coup
        self.echiquier.set_piece(arrivee[0], arrivee[1], piece)
        self.echiquier.set_piece(depart[0], depart[1], "")
        
        return sauvegarde
    
    def annuler_coup_simule(self, sauvegarde):
        """Annule un coup simulé"""
        piece = sauvegarde["piece"]
        depart = sauvegarde["depart"]
        arrivee = sauvegarde["arrivee"]
        cible = sauvegarde["cible"]
        
        # Remettre les pièces à leur position d'origine
        self.echiquier.set_piece(depart[0], depart[1], piece)
        self.echiquier.set_piece(arrivee[0], arrivee[1], cible)

    def est_en_echec(self, couleur):
        """Vérifie si un joueur est en échec"""
        roi_pos = self.trouver_roi(couleur)
        if roi_pos is None:
            return False
            
        # Parcourir toutes les pièces adverses
        for x in range(8):
            for y in range(8):
                piece = self.echiquier.get_piece(x, y)
                if piece:
                    # Si la pièce est de la couleur adverse
                    if (couleur == "Blanc" and piece.islower()) or \
                       (couleur == "Noir" and piece.isupper()):
                        # Vérifier si la pièce peut atteindre le roi
                        if self.valider_mouvement(piece, (x, y), roi_pos, self.echiquier.get_piece(roi_pos[0], roi_pos[1])):
                            print(f"Le roi en {roi_pos} est menacé par {piece} en ({x}, {y})")
                            return True
        return False
    
    def est_en_echec_et_mat(self, couleur):
        """Vérifie si un joueur est en échec et mat"""
        if not self.est_en_echec(couleur):
            return False

        # Parcourir toutes les pièces du joueur
        for x in range(8):
            for y in range(8):
                piece = self.echiquier.get_piece(x, y)
                if piece:
                    # Vérifier si c'est une pièce du joueur
                    if (couleur == "Blanc" and piece.isupper()) or \
                       (couleur == "Noir" and piece.islower()):
                        # Essayer tous les mouvements possibles
                        for dest_x in range(8):
                            for dest_y in range(8):
                                if (x, y) != (dest_x, dest_y):  # Éviter de tester la position actuelle
                                    cible = self.echiquier.get_piece(dest_x, dest_y)
                                    if self.valider_mouvement(piece, (x, y), (dest_x, dest_y), cible):
                                        # Simuler le coup
                                        sauvegarde = self.simuler_coup((x, y), (dest_x, dest_y))
                                        if not self.est_en_echec(couleur):
                                            self.annuler_coup_simule(sauvegarde)
                                            return False  # Il existe au moins un coup pour échapper à l'échec
                                        self.annuler_coup_simule(sauvegarde)
        return True 

    def trouver_roi(self, couleur):
        """Trouve la position du roi pour une couleur."""
        for x in range(8):
            for y in range(8):
                piece = self.echiquier.get_piece(x, y)
                if piece == ("R" if couleur == "Blanc" else "r"):
                    return (x, y)
        return None

    def valider_roi_avec_echec(self, piece, depart, arrivee, dx, dy):
        """Valide le mouvement du roi en tenant compte de l'échec"""
        # Vérifier le mouvement de base du roi
        if not (abs(dx) <= 1 and abs(dy) <= 1):
            return False
            
        # Simuler le mouvement pour voir si le roi serait en échec
        couleur = "Blanc" if piece.isupper() else "Noir"
        sauvegarde = self.simuler_coup(depart, arrivee)
        roi_en_echec = self.est_en_echec(couleur)
        self.annuler_coup_simule(sauvegarde)
        
        return not roi_en_echec
    
    def get_zones_menacees(self, couleur):
        """Retourne les cases menacées par les pièces adverses."""
        zones_menacees = ArbreBinaireRecherche()
        couleur_adverse = "Noir" if couleur == "Blanc" else "Blanc"

        for x in range(8):
            for y in range(8):
                piece = self.echiquier.get_piece(x, y)
                if not piece:
                    continue
                    
                # Vérifie si la pièce appartient à l'adversaire
                if (couleur_adverse == "Blanc" and piece.isupper()) or \
                (couleur_adverse == "Noir" and piece.islower()):
                    
                    piece_type = piece.upper()
                    
                    if piece_type == "P":  # Pion
                        # Les pions menacent en diagonale
                        direction = 1 if piece.isupper() else -1
                        if 0 <= x + direction < 8:
                            if y - 1 >= 0:
                                zones_menacees.inserer((x + direction, y - 1))
                            if y + 1 < 8:
                                zones_menacees.inserer((x + direction, y + 1))
                    
                    elif piece_type == "C":  # Cavalier
                        # Les 8 mouvements possibles du cavalier
                        mouvements = [
                            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
                            (1, -2), (1, 2), (2, -1), (2, 1)
                        ]
                        for dx, dy in mouvements:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < 8 and 0 <= ny < 8:
                                zones_menacees.inserer((nx, ny))
                    
                    elif piece_type in ["T", "F", "D", "R"]:  # Tour, Fou, Dame, Roi
                        # Définir les directions de mouvement selon le type de pièce
                        directions = []
                        if piece_type in ["T", "D"]:  # Tour et Dame: horizontale et verticale
                            directions.extend([(0, 1), (0, -1), (1, 0), (-1, 0)])
                        if piece_type in ["F", "D"]:  # Fou et Dame: diagonales
                            directions.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
                        if piece_type == "R":  # Roi: toutes les directions mais une seule case
                            directions = [(dx, dy) for dx in [-1, 0, 1] for dy in [-1, 0, 1] if dx != 0 or dy != 0]
                        
                        # Parcourir les directions
                        for dx, dy in directions:
                            nx, ny = x + dx, y + dy
                            distance = 1
                            
                            # Pour le roi, on ne va qu'à une case de distance
                            max_distance = 1 if piece_type == "R" else 7
                            
                            while 0 <= nx < 8 and 0 <= ny < 8 and distance <= max_distance:
                                zones_menacees.inserer((nx, ny))
                                # S'arrêter si on rencontre une pièce
                                if self.echiquier.get_piece(nx, ny):
                                    break
                                nx, ny = nx + dx, ny + dy
                                distance += 1

        return zones_menacees.parcourir_infixe()

    def get_deplacements_possibles(self, piece, position):
        """Renvoie une liste des cases où une pièce peut se déplacer."""
        deplacements = []
        for dx in range(-7, 8):
            for dy in range(-7, 8):
                arrivee = (position[0] + dx, position[1] + dy)
                # Vérifiez que l'arrivée est dans les limites
                if 0 <= arrivee[0] < 8 and 0 <= arrivee[1] < 8:
                    cible = self.echiquier.get_piece(*arrivee)
                    if self.valider_mouvement(piece, position, arrivee, cible):
                        deplacements.append(arrivee)
        return deplacements

