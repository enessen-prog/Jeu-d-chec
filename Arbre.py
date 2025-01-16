class Noeud:
    def __init__(self, valeur):
        self.valeur = valeur
        self.gauche = None
        self.droite = None

class ArbreBinaireRecherche:
    def __init__(self):
        self.racine = None

    def inserer(self, valeur):
        """Insère une valeur dans l'arbre binaire de recherche."""
        if self.racine is None:
            self.racine = Noeud(valeur)
        else:
            self._inserer_rec(self.racine, valeur)

    def _inserer_rec(self, noeud, valeur):
        """Insertion récursive d'une valeur."""
        if valeur < noeud.valeur:
            if noeud.gauche is None:
                noeud.gauche = Noeud(valeur)
            else:
                self._inserer_rec(noeud.gauche, valeur)
        elif valeur > noeud.valeur:
            if noeud.droite is None:
                noeud.droite = Noeud(valeur)
            else:
                self._inserer_rec(noeud.droite, valeur)

    def chercher(self, valeur):
        """Cherche une valeur dans l'arbre."""
        return self._chercher_rec(self.racine, valeur)

    def _chercher_rec(self, noeud, valeur):
        """Recherche récursive d'une valeur."""
        if noeud is None:
            return False
        if valeur == noeud.valeur:
            return True
        elif valeur < noeud.valeur:
            return self._chercher_rec(noeud.gauche, valeur)
        else:
            return self._chercher_rec(noeud.droite, valeur)

    def parcourir_infixe(self, noeud=None, valeurs=None):
        """Parcourt l'arbre en ordre infixe et renvoie les valeurs."""
        if valeurs is None:
            valeurs = []
        if noeud is None:
            noeud = self.racine
        if noeud.gauche:
            self.parcourir_infixe(noeud.gauche, valeurs)
        valeurs.append(noeud.valeur)
        if noeud.droite:
            self.parcourir_infixe(noeud.droite, valeurs)
        return valeurs
