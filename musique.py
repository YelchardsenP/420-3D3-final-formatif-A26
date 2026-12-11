# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================
from abc import ABC, abstractmethod



# ============================================================
# ComposantAudio
# ============================================================

class ComposantAudio(ABC):

    @abstractmethod
    def duree_totale():
        pass

    @abstractmethod
    def nombre_pistes():
        pass

    @abstractmethod
    def afficher():
        pass




    

# ============================================================
# Chanson
# ============================================================

class Chanson(ComposantAudio):
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre   = titre
        self._artiste = artiste
        self._duree   = duree   # en secondes

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    
    def duree_totale(self) -> float:
        return self._duree

    def nombre_pistes(self):
        return 1

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")


# ============================================================
# Album
# ============================================================

class Album(ComposantAudio):
    def __init__(self, titre: str, artiste: str):
        self._titre    = titre
        self._artiste  = artiste
        self._chansons: list[Chanson]  = []  # contient uniquement des Chanson

    @property
    def titre(self) -> str:
        return self._titre

    def ajouter(self, chanson: Chanson) -> None:
        self._chansons.append(chanson)

    def duree_totale(self) -> float:
        return sum(e.duree_totale() for e in self._chansons)

    def nombre_pistes(self) -> int:
        return sum(e.nombre_pistes() for e in self._chansons)   # suppose que chaque élément est une Chanson

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for c in self._chansons:
            c.afficher(indent + 1)


# ============================================================
# Playlist
# ============================================================

class Playlist(ComposantAudio):
    def __init__(self, nom: str):
        self._nom      = nom
        self._elements: list[Chanson, Album, Playlist] = []  # peut contenir des Chanson, Album ou Playlist

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, element) -> None:
        self._elements.append(element)

    def duree_totale(self) -> float:
        return sum(e.duree_totale() for e in self._elements)

    def nombre_pistes(self) -> int:
        return sum(e.nombre_pistes() for e in self._elements)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._elements:
            e.afficher(indent + 1)

# ============================================================
# FABRIQUE
# ============================================================


def creer_composant(type_composant: str, donnees: dict): -> ComposantAudio:

    _composants = {
        "chanson": Chanson,
        "album": Album,
        "playlist": Playlist,
    }

    cle = type_composant.lower()
    classe = _composants.get(cle)
    if not classe:
        raise ValueError(f"Type de composant inconnu : {type_composant}")
    return classe 

    # STUFF
    if type_composant == "chanson":
        return Chanson(donnees["titre"], donnees["artiste"], donnees["duree"])
    
    elif type_composant == "album":
         return Chanson(donnees["titre"], donnees["artiste"], donnees["duree"])
    
    elif type_composant == "playlist":
        return Playlist(donnees["nom"])


    

# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Chansons
    s1 = Chanson("Bohemian Rhapsody", "Queen",   354.0)
    s2 = Chanson("We Will Rock You",  "Queen",   122.0)
    s3 = Chanson("Thriller",          "Jackson", 358.0)
    s4 = Chanson("Billie Jean",       "Jackson", 294.0)
    s5 = Chanson("Hotel California",  "Eagles",  391.0)

    # Album
    album_queen = Album("Greatest Hits", "Queen")
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = Album("Thriller", "Michael Jackson")
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    # Playlist simple
    ma_playlist = Playlist("Soirée Classic Rock")
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (1 niveau — fonctionne mais c'est fragile)
    mega_playlist = Playlist("Méga soirée")
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    # Affichage
    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")