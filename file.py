class File:
    def __init__(self):
        self.elements = []

    def ajouter_element(self, liste, element):
        # Ajoute un élément à la fin de la liste
        nouvelle_liste = []
        for e in liste:
            nouvelle_liste += [e]
        nouvelle_liste += [element]
        return nouvelle_liste

    def retirer_premier(self, liste):
        # Retire et retourne le premier élément de la liste
        nouvelle_liste = []
        premier = None
        for i in range(1, len(liste)):
            nouvelle_liste += [liste[i]]
        if len(liste) > 0:
            premier = liste[0]
        return nouvelle_liste, premier

    def ajouter(self, joueur):
        self.elements = self.ajouter_element(self.elements, joueur)

    def retirer(self):
        self.elements, premier = self.retirer_premier(self.elements)
        return premier

    def prochain(self):
        return self.elements[0] if len(self.elements) > 0 else None

    def est_vide(self):
        return len(self.elements) == 0
