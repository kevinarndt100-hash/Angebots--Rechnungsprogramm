import json
from Logik.angebot import Angebot
from Logik.position import Position

def dokument_speichern(angebot, dateiname):
    daten = {
    "kunde": angebot.kunde,
    "mwst_satz": angebot.mwst_satz,
    "positionen": [
        {
            "id": p.id,
            "beschreibung": p.beschreibung,
            "menge": p.menge,
            "einheit": p.einheit,
            "einzelpreis": p.einzelpreis
            }
            for p in angebot.positionen
        ]
    }
    with open(dateiname, 'w', encoding='utf-8') as f:
        json.dump(daten, f, ensure_ascii=False, indent=2)

def dokument_laden(dateiname):
    with open(dateiname, 'r', encoding='utf-8') as f:
        daten = json.load(f)
    angebot = Angebot(daten["kunde"], daten["mwst_satz"])
    for p_data in daten["positionen"]:
        position = Position(
            p_data["id"],
            p_data["beschreibung"],
            p_data["menge"],
            p_data["einheit"],
            p_data["einzelpreis"]
            )
        angebot.position_hinzufuegen(position)
    return angebot