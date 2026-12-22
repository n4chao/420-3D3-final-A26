# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================




#interface commune 

from abc import ABC, abstractmethod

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
# Employe (feuille)
# ============================================================

class Employe(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom


    @property
    def nom(self) -> str:
        return self._nom

    def ventes(self) -> list:
        for v in _ventes:
            if v["employe"] == self._nom:
                return _ventes
            
    def ventes_totales(self) -> float:
        total = 0.0
        for v in _ventes:
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        return len(self._mes_ventes())

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
#composite
# ============================================================

class Composite(ComposantVentes):
    label = ""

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
        print(f"{prefix}{self.label} {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# Succursale
# ============================================================

class Succursale(Composite):
    label = "🏬 Succursale : "

    def ajouter_employe(self, employe: Employe) -> None:
        self._enfants.append(employe)



# ============================================================
# Region
# ============================================================

class Region(Composite):
    label = "🗺️ Région : "

# ============================================================
# Compagnie
# ============================================================


class Compagnie(Composite):
    label = "🏢 Compagnie : "

    def ajouter_region(self, region : Region) -> None:
        self._enfants.append(region)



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
