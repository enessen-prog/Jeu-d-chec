class Pile:
    def __init__(self):
        self.elements = []

    def ajouter_element(self, liste, element):
        # Ajoute un élément à la fin de la liste
        nouvelle_liste = []
        for e in liste:
            nouvelle_liste += [e]
        nouvelle_liste += [element]
        return nouvelle_liste

    def supprimer_dernier(self, liste):
        # Supprime et retourne le dernier élément de la liste
        nouvelle_liste = []
        dernier = None
        for i in range(len(liste) - 1):
            nouvelle_liste += [liste[i]]
        if len(liste) > 0:
            dernier = liste[len(liste) - 1]
        return nouvelle_liste, dernier

    def empiler(self, coup):
        self.elements = self.ajouter_element(self.elements, coup)
        print(f"Empilé : {coup}") 

    def depiler(self):
        self.elements, dernier = self.supprimer_dernier(self.elements)
        if dernier is not None:
            print(f"Dépilé : {dernier}")  
        else:
            print("La pile est vide, rien à dépiler.")
        return dernier

    def est_vide(self):
        return len(self.elements) == 0

    def dernier_coup(self):
        return self.elements[len(self.elements) - 1] if not self.est_vide() else None
