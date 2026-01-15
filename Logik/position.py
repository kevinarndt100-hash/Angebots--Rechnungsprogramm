class Position:
    def __init__(self, id, beschreibung, menge, einheit, einzelpreis):
        self.id = id 
        self.beschreibung = beschreibung
        self.menge = menge
        self.einheit = einheit
        self.einzelpreis = einzelpreis

    def gesamtpreis(self):
        return self.menge * self.einzelpreis






