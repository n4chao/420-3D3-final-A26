# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

from abc import ABC, abstractmethod


# ============================================================
# Component : interface commune
# ============================================================

# CHANGEMENT : interface commune, méthodes abstraites sans code
class ComposantVentes(ABC):

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

_ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}


def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
    _ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


def total_par_categorie() -> dict:
    totaux = {}
    for v in _ventes:
        totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
    return totaux


def historique() -> list:
    return list(_ventes)



# ============================================================
# Leaf : Employe
# ============================================================

# CHANGEMENT : feuille du composite (hérite du nom et de _ligne)
class Employe(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    # CHANGEMENT : filtrage des ventes regroupé ici
    def _mes_ventes(self) -> list:
        return [v for v in _ventes if v["employe"] == self._nom]

    def ventes_totales(self) -> float:
        return sum((v["montant"] for v in self._mes_ventes()), 0.0)

    def nombre_transactions(self) -> int:
        return len(self._mes_ventes())

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Composite
# ============================================================

# CHANGEMENT : nouvelle classe, la logique répétée est maintenant ici
class GroupeVentes(ComposantVentes):
    libelle = ""

    def __init__(self, nom: str):
        self._nom = nom
        self._enfants: list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, composant: ComposantVentes) -> None:
        self._enfants.append(composant)

    def ventes_totales(self) -> float:
        return sum((e.ventes_totales() for e in self._enfants), 0.0)

    def nombre_transactions(self) -> int:
        return sum(e.nombre_transactions() for e in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}{self.libelle}{self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)


# CHANGEMENT : hérite de GroupeVentes, calculs répétés supprimés
class Succursale(GroupeVentes):
    libelle = "🏬 Succursale : "

    def ajouter_employe(self, employe: Employe) -> None:
        self.ajouter(employe)


# CHANGEMENT : hérite de GroupeVentes, calculs répétés supprimés
class Region(GroupeVentes):
    libelle = "🗺️ Région : "

    def ajouter_succursale(self, succursale: Succursale) -> None:
        self.ajouter(succursale)


# CHANGEMENT : hérite de GroupeVentes, calculs répétés supprimés
class Compagnie(GroupeVentes):
    libelle = "🏢 Compagnie : "

    def ajouter_region(self, region: Region) -> None:
        self.ajouter(region)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")