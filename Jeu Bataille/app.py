import random
import tkinter as tk
from collections import deque


# ----------------------------
# Carte
# ----------------------------
class Carte:
    VALEURS = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
        "7": 7, "8": 8, "9": 9, "10": 10,
        "Valet": 11, "Dame": 12, "Roi": 13, "As": 14
    }

    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur
        self.poids = Carte.VALEURS[valeur]

    def __str__(self):
        return f"{self.valeur} de {self.couleur}"


# ----------------------------
# Paquet
# ----------------------------
class Paquet:
    COULEURS = ["Cœur", "Carreau", "Trèfle", "Pique"]

    def __init__(self):
        self.cartes = [
            Carte(valeur, couleur)
            for couleur in Paquet.COULEURS
            for valeur in Carte.VALEURS
        ]

    def melanger(self):
        random.shuffle(self.cartes)


# ----------------------------
# Joueur
# ----------------------------
class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.cartes = deque()

    def jouer(self):
        return self.cartes.popleft() if self.cartes else None

    def ajouter(self, cartes):
        self.cartes.extend(cartes)

    def nombre(self):
        return len(self.cartes)


# ----------------------------
# Jeu avec Interface
# ----------------------------
class JeuBatailleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jeu de la Bataille")

        self.joueur = Joueur("Vous")
        self.ordi = Joueur("Ordinateur")

        self.cartes_en_jeu = []

        self.creer_interface()

    def creer_interface(self):
        self.label_titre = tk.Label(self.root, text="JEU DE LA BATAILLE", font=("Arial", 18, "bold"))
        self.label_titre.pack(pady=10)

        self.label_info = tk.Label(self.root, text="Cliquez sur Commencer la partie", font=("Arial", 12))
        self.label_info.pack(pady=5)

        self.label_cartes = tk.Label(self.root, text="", font=("Arial", 11))
        self.label_cartes.pack(pady=10)

        self.label_score = tk.Label(self.root, text="", font=("Arial", 11))
        self.label_score.pack(pady=5)

        self.bouton_start = tk.Button(self.root, text="Commencer la partie", command=self.commencer)
        self.bouton_start.pack(pady=5)

        self.bouton_tour = tk.Button(self.root, text="Jouer un tour", command=self.jouer_tour, state="disabled")
        self.bouton_tour.pack(pady=5)

    def commencer(self):
        paquet = Paquet()
        paquet.melanger()

        for i, carte in enumerate(paquet.cartes):
            if i % 2 == 0:
                self.joueur.cartes.append(carte)
            else:
                self.ordi.cartes.append(carte)

        self.label_info.config(text="Au tour de : Vous")
        self.bouton_tour.config(state="normal")
        self.bouton_start.config(state="disabled")
        self.mettre_a_jour_score()

    def jouer_tour(self):
        if self.joueur.nombre() == 0 or self.ordi.nombre() == 0:
            self.fin_partie()
            return

        self.cartes_en_jeu = []

        carte_joueur = self.joueur.jouer()
        carte_ordi = self.ordi.jouer()

        self.cartes_en_jeu.extend([carte_joueur, carte_ordi])

        texte = (
            f"Vous jouez : {carte_joueur}\n"
            f"L'ordinateur joue : {carte_ordi}\n"
        )

        if carte_joueur.poids > carte_ordi.poids:
            self.joueur.ajouter(self.cartes_en_jeu)
            texte += "\n👉 Vous remportez le tour"

        elif carte_joueur.poids < carte_ordi.poids:
            self.ordi.ajouter(self.cartes_en_jeu)
            texte += "\n👉 L'ordinateur remporte le tour"

        else:
            texte += "\n⚔️ BATAILLE ! (égalité)"
            self.joueur.ajouter(self.cartes_en_jeu)

        self.label_cartes.config(text=texte)
        self.mettre_a_jour_score()

        if self.joueur.nombre() == 0 or self.ordi.nombre() == 0:
            self.fin_partie()

    def mettre_a_jour_score(self):
        self.label_score.config(
            text=f"Vos cartes : {self.joueur.nombre()} | Cartes ordinateur : {self.ordi.nombre()}"
        )

    def fin_partie(self):
        self.bouton_tour.config(state="disabled")

        if self.joueur.nombre() > self.ordi.nombre():
            gagnant = "VOUS"
        else:
            gagnant = "L'ORDINATEUR"

        self.label_info.config(text="Partie terminée")
        self.label_cartes.config(text=f"🏆 Gagnant est : {gagnant}")


# ----------------------------
# Lancement
# ----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = JeuBatailleGUI(root)
    root.mainloop()
