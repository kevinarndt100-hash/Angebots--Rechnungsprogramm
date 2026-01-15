from .position import Position

class Angebot:
    def __init__(self, kunde, mwst_satz=0.19):
        self.kunde = kunde
        self.mwst_satz = mwst_satz
        self.positionen = []

    def position_hinzufuegen(self, position):
        self.positionen.append(position)

    def position_aendern(self, position_id, menge=None, einheit=None, einzelpreis=None, beschreibung=None):
        for p in self.positionen:
            if p.id == position_id:
                if menge is not None:
                    p.menge = menge
                if einheit is not None:
                    p.einheit = einheit
                if einzelpreis is not None:
                    p.einzelpreis = einzelpreis
                if beschreibung is not None:
                    p.beschreibung = beschreibung
                return True
        return False
    
    def position_entfernen(self, position_id):
        for i, p in enumerate(self.positionen):
            if p.id == position_id:
                del self.positionen[i]
                return True
        return False
    
    def position_liste(self):
        return [
            {
                "id": p.id,
                "beschreibung": p.beschreibung,
                "menge": p.menge,
                "einheit": p.einheit,
                "einzelpreis": p.einzelpreis,
                "gesamtpreis": p.gesamtpreis()
            }
            for p in self.positionen
        ]
    
    def zwischensumme(self):
        return sum(p.gesamtpreis() for p in self.positionen)

    def mwst_betrag(self):
        return self.zwischensumme() * self.mwst_satz

    def gesamtpreis(self, mit_mwst=True):
        if mit_mwst:
            return self.zwischensumme() + self.mwst_betrag()
        return self.zwischensumme()