import tkinter as tk
from tkinter import PhotoImage, messagebox
import jeuEchec,ma_liste
from pile import Pile
from PIL import Image, ImageTk
from file import File

class IhmEchec:
    def __init__(self, root):
        self.root = root
        self.jeu = jeuEchec.JeuEchec()
        self.selected_piece = None

        # Compteurs pour le nombre d'utilisations de la recommandation
        self.recommandations_blanc = 3  # Initialiser à 3 pour chaque joueur
        self.recommandations_noir = 3

        self.images = {}    
        self.load_images()

        self.pile_coups = Pile()
        self.create_widgets()

        # Label pour afficher le tour actuel
        self.turn_label = tk.Label(
            self.root,
            text="Tour: Blanc",
            font=("Arial", 14, "bold"),
            bg="white",
            relief="raised",
            padx=10,
            pady=5
        )
        self.turn_label.pack(side=tk.TOP, pady=10)

        

    def resize_image(self, file_path, size):
        """Redimensionne une image à la taille spécifiée."""
        try:
            image = Image.open(file_path)
            image = image.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        except Exception as e:
            print(f"Erreur lors du chargement de l'image {file_path}: {e}")
            return None

    def load_images(self):
        """Charge les images des pièces d'échecs."""
        self.images = {
            "P": self.resize_image("Images/PB.png", (60, 60)),  # Pion blanc
            "p": self.resize_image("Images/PN.png", (60, 60)),  # Pion noir
            "R": self.resize_image("Images/RB.png", (60, 60)),  # Roi blanc
            "r": self.resize_image("Images/RN.png", (60, 60)),  # Roi noir
            "D": self.resize_image("Images/DB.png", (60, 60)),  # Dame blanche
            "d": self.resize_image("Images/DN.png", (60, 60)),  # Dame noire
            "T": self.resize_image("Images/TB.png", (60, 60)),  # Tour blanche
            "t": self.resize_image("Images/TN.png", (60, 60)),  # Tour noire
            "F": self.resize_image("Images/FB.png", (60, 60)),  # Fou blanc
            "f": self.resize_image("Images/FN.png", (60, 60)),  # Fou noir
            "C": self.resize_image("Images/CB.png", (60, 60)),  # Cavalier blanc
            "c": self.resize_image("Images/CN.png", (60, 60)),  # Cavalier noir
        }

    def create_widgets(self):
        """Crée le plateau de jeu et les widgets d'interface."""
        # Créer un frame pour le plateau de jeu
        board_frame = tk.Frame(self.root)
        board_frame.pack(side=tk.LEFT)

        # Créer un Canvas pour le plateau de jeu
        self.canvas = tk.Canvas(board_frame, width=480, height=480)
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.on_click)  # Lier le clic sur le Canvas

        # Créer un frame pour l'historique des coups
        history_frame = tk.Frame(self.root, width=200)
        history_frame.pack(side=tk.RIGHT, fill=tk.Y)

        # Label pour l'historique
        tk.Label(history_frame, text="Historique des coups").pack()

        # Liste pour afficher les coups
        self.history_listbox = tk.Listbox(history_frame, height=30, width=30)
        self.history_listbox.pack(fill=tk.Y, padx=5, pady=5)
        self.history_listbox.bind("<<ListboxSelect>>", self.on_history_select)

        # Bouton pour revenir à l'état actuel
        self.reset_button = tk.Button(history_frame, text="Revenir à l'état actuel", command=self.restore_current_state)
        self.reset_button.pack(pady=5)

        # Bouton pour afficher les coups recommandés
        self.recommend_button = tk.Button(history_frame, text="Recommander des coups", command=self.recommander_coups)
        self.recommend_button.pack(pady=5)

        # Frame pour afficher le nombre restant d'utilisations
        self.remaining_label = tk.Label(history_frame, text=f"Reste d'utilisation de la recommandation : {self.recommandations_blanc} (Blanc)", font=("Arial", 12))
        self.remaining_label.pack(pady=10)

        self.update_board() # Mettre à jour le plateau au démarrage

    def update_board(self):
        """Met à jour l'affichage du plateau avec les images des pièces."""
        self.canvas.delete("all")

        # Dessiner les cases du plateau
        for x in range(8):
            for y in range(8):
                color = "white" if (x + y) % 2 == 0 else "grey"
                self.canvas.create_rectangle(
                    y * 60, x * 60, (y + 1) * 60, (x + 1) * 60,
                    fill=color, outline="black"
                )

                piece = self.jeu.echiquier.get_piece(x, y)
                if piece:
                    self.canvas.create_image(
                        y * 60 + 30, x * 60 + 30,
                        image=self.images.get(piece, ""),
                        tags="piece"
                    )

        # Afficher le carré de sélection si une pièce est sélectionnée
        if self.selected_piece:
            row, col = self.selected_piece
            self.canvas.create_rectangle(
                col * 60, row * 60, (col + 1) * 60, (row + 1) * 60,
                outline="green", width=3
            )

    def on_click(self, event):
        """Gestion du clic sur une case du plateau."""
        col = event.x // 60
        row = event.y // 60

        # Utiliser la classe File pour obtenir le joueur actuel
        current_turn = self.jeu.file_joueurs.prochain()

        if self.selected_piece is None:
            piece = self.jeu.echiquier.get_piece(row, col)
            if piece and self.is_valid_piece_for_current_turn(piece, current_turn):
                self.selected_piece = (row, col)
                self.update_board()
        else:
            start_row, start_col = self.selected_piece
            if self.jeu.jouer_coup((start_row, start_col), (row, col)):
                # Créer une nouvelle instance de MaListe pour l'état actuel
                nouvel_etat = ma_liste.MaListe()

                # Copier l'état actuel de l'échiquier
                for i in range(8):
                    for j in range(8):
                        piece = self.jeu.echiquier.get_piece(i, j)
                        nouvel_etat.set_piece(i, j, piece)

                # Sauvegarder le coup et l'état
                self.pile_coups.empiler({
                    "coup": f"{current_turn}: ({start_row}, {start_col}) -> ({row}, {col})",
                    "etat": nouvel_etat
                })

                self.update_history_list()
                self.update_board()

                # Vérifier l'échec et mat
                couleur_adverse = "Noir" if current_turn == "Blanc" else "Blanc"
                if self.jeu.est_en_echec_et_mat(couleur_adverse):
                    messagebox.showinfo("Fin de partie", 
                        f"Échec et mat ! Le joueur {current_turn} a gagné !")

                # Utiliser la classe File pour changer de tour
                self.jeu.file_joueurs.retirer()  # Retirer le joueur actuel
                self.jeu.file_joueurs.ajouter("Blanc" if current_turn == "Noir" else "Noir")  # Ajouter l'autre joueur
                self.switch_turn()

            self.selected_piece = None
            self.update_board()

    def update_history_list(self):
        """Met à jour la liste affichant l'historique des coups."""
        self.history_listbox.delete(0, tk.END)  # Effacer la liste
        for coup in self.pile_coups.elements:
            self.history_listbox.insert(tk.END, coup["coup"])

    def on_history_select(self, event):
        """Affiche l'état de l'échiquier correspondant au coup sélectionné."""
        if not self.history_listbox.curselection():
            return
        index = self.history_listbox.curselection()[0]
        coup_selectionne = self.pile_coups.elements[index]
        
        # Restaurer l'état depuis la MaListe stockée
        etat_selectionne = coup_selectionne["etat"]
        for i in range(8):
            for j in range(8):
                piece = etat_selectionne.get_piece(i, j)
                self.jeu.echiquier.set_piece(i, j, piece)
        
        self.update_board()

    def restore_current_state(self):
        """Revenir à l'état actuel de l'échiquier."""
        if not self.pile_coups.est_vide():
            dernier_coup = self.pile_coups.dernier_coup()
            etat_final = dernier_coup["etat"]
            
            for i in range(8):
                for j in range(8):
                    piece = etat_final.get_piece(i, j)
                    self.jeu.echiquier.set_piece(i, j, piece)
        
        self.update_board()

    def is_valid_piece_for_current_turn(self, piece, current_turn):
        """Vérifie si la pièce appartient au joueur actuel."""
        return (current_turn == "Blanc" and piece.isupper()) or (current_turn == "Noir" and piece.islower())

    def switch_turn(self):
        """Change le tour du joueur en utilisant la file."""
        # Mettre à jour l'affichage du tour actuel
        current_turn = self.jeu.file_joueurs.prochain()
        self.turn_label.config(text=f"Tour: {current_turn}")

        # Mettre à jour l'étiquette avec les recommandations restantes pour le joueur actuel
        if current_turn == "Blanc":
            self.remaining_label.config(text=f"Reste d'utilisation de la recommandation : {self.recommandations_blanc} (Blanc)")
        else:
            self.remaining_label.config(text=f"Reste d'utilisation de la recommandation : {self.recommandations_noir} (Noir)")

    def restart_game(self):
        """Redémarre le jeu en réinitialisant l'échiquier."""
        self.jeu = jeuEchec.JeuEchec()  # Réinitialisation du jeu
        self.pile_coups= Pile()  # Réinitialisation de la pile
        self.update_history_list()  # Réinitialisation de l'historique
        self.update_board()
        self.current_turn = "Blanc"
        self.recommandations_blanc = 3  # Initialiser à 3 pour chaque joueur
        self.recommandations_noir = 3

    def recommander_coups(self):
        """
        Affiche les recommandations de coups sûrs.
        Ne montre que les coups qui ne mettent pas la pièce en danger.
        """
        current_turn = self.jeu.file_joueurs.prochain()

        # Vérifier le nombre de recommandations restantes
        if current_turn == "Blanc" and self.recommandations_blanc <= 0:
            messagebox.showinfo("Limite atteinte", "Vous n'avez plus de recommandation disponible.")
            return
        elif current_turn == "Noir" and self.recommandations_noir <= 0:
            messagebox.showinfo("Limite atteinte", "Vous n'avez plus de recommandation disponible.")
            return

        self.canvas.delete("recommendation")  # Efface les recommandations précédentes

        # Obtenir les zones menacées par l'adversaire
        zones_menacees = self.jeu.get_zones_menacees(current_turn)
        coups_recommandes = False

        # Parcourir toutes les pièces du joueur actuel
        for x in range(8):
            for y in range(8):
                piece = self.jeu.echiquier.get_piece(x, y)
                if not piece or not self.is_valid_piece_for_current_turn(piece, current_turn):
                    continue

                # Obtenir les déplacements possibles
                coups_possibles = self.jeu.get_deplacements_possibles(piece, (x, y))
                
                for coup in coups_possibles:
                    # Vérifier si le coup est sûr (pas dans une zone menacée)
                    if coup not in zones_menacees:
                        self.dessiner_fleche((x, y), coup)
                        coups_recommandes = True

        # Décrémenter le compteur de recommandations
        if current_turn == "Blanc":
            self.recommandations_blanc -= 1
            self.remaining_label.config(text=f"Reste d'utilisation de la recommandation : {self.recommandations_blanc} (Blanc)")
        else:
            self.recommandations_noir -= 1
            self.remaining_label.config(text=f"Reste d'utilisation de la recommandation : {self.recommandations_noir} (Noir)")

        if not coups_recommandes:
            messagebox.showinfo("Recommandation", "Aucun coup sûr n'est disponible pour le moment.")

    def dessiner_fleche(self, depart, arrivee):
        """
        Dessine une flèche entre deux cases pour indiquer un coup recommandé.
        """
        taille = 60
        x1 = depart[1] * taille + taille // 2
        y1 = depart[0] * taille + taille // 2
        x2 = arrivee[1] * taille + taille // 2
        y2 = arrivee[0] * taille + taille // 2
        
        # Calculer le point d'arrivée légèrement avant la case cible pour une meilleure visibilité
        longueur = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        if longueur > 0:
            facteur = (longueur - 15) / longueur  # Raccourcir la flèche de 15 pixels
            x2 = x1 + (x2 - x1) * facteur
            y2 = y1 + (y2 - y1) * facteur
        
        # Dessiner la flèche avec une couleur semi-transparente
        self.canvas.create_line(
            x1, y1, x2, y2,
            fill="#ff0000",
            width=3,
            arrow=tk.LAST,
            arrowshape=(16, 20, 6),
            tags="recommendation"
        )


    
    

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Jeu d'Échecs")
    app = IhmEchec(root)

    # Ajouter un menu pour redémarrer le jeu
    menu = tk.Menu(root)
    game_menu = tk.Menu(menu, tearoff=0)
    game_menu.add_command(label="Redémarrer la partie", command=app.restart_game)
    menu.add_cascade(label="Options", menu=game_menu)
    root.config(menu=menu)

    root.mainloop()