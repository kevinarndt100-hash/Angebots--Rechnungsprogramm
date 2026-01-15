import json
import os

KUNDEN_DATEI = os.path.join(os.path.dirname(__file__), '../Daten/Kunden.json')

def lade_kunden():
    if not os.path.exists(KUNDEN_DATEI):
        with open(KUNDEN_DATEI, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []
    with open(KUNDEN_DATEI, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def speichere_kunden(kunden_liste):
    with open(KUNDEN_DATEI, 'w', encoding='utf-8') as f:
        json.dump(kunden_liste, f, indent=2)

def kunden_hinzufuegen(name):
    kunden_liste = lade_kunden()
    if name not in kunden_liste:
        kunden_liste.append(name)
        speichere_kunden(kunden_liste)