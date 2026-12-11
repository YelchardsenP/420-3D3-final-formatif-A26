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