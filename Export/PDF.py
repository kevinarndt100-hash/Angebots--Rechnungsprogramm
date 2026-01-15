from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from Utils.format import format_währung

def angebot_als_pdf_speichern(angebot, dateiname):
    c = canvas.Canvas(dateiname, pagesize=A4)
    width, height = A4
    margin = 2 * cm
    y = height - margin

    # Überschrift
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, y, f"Angebot für {angebot.kunde}")
    y -= 2*cm

    # Spaltenbreite dynamisch berechnen
    col_beschreibung = width - 2*margin - 12*cm  # restlicher Platz für Beschreibung
    col_menge = margin + col_beschreibung + 1*cm
    col_einheit = col_menge + 2*cm
    col_einzelpreis = col_einheit + 3*cm
    col_gesamtpreis = col_einzelpreis + 3*cm

    # Tabellenkopf
    def tabelle_kopf():
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margin, y, "Beschreibung")
        c.drawString(col_menge, y, "Menge")
        c.drawString(col_einheit, y, "Einheit")
        c.drawString(col_einzelpreis, y, "Einzelpreis")
        c.drawString(col_gesamtpreis, y, "Gesamtpreis")
    
    tabelle_kopf()
    y -= 0.5*cm
    c.setFont("Helvetica", 10)

    # Positionen
    for pos in angebot.positionen:
        if y < margin + 3*cm:  # Seitenumbruch
            c.showPage()
            y = height - margin
            tabelle_kopf()
            y -= 0.5*cm
            c.setFont("Helvetica", 10)

        c.drawString(margin, y, pos.beschreibung)
        c.drawRightString(col_menge+1*cm, y, str(pos.menge))
        c.drawString(col_einheit, y, pos.einheit)
        c.drawRightString(col_einzelpreis+1*cm, y, format_währung(pos.einzelpreis))
        c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(pos.gesamtpreis()))
        y -= 0.6*cm

    # Summen
    y -= 1*cm
    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(col_einzelpreis+1*cm, y, "Zwischensumme:")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(angebot.zwischensumme()))
    y -= 0.5*cm
    c.drawRightString(col_einzelpreis+1*cm, y, f"MwSt ({angebot.mwst_satz*100:.0f}%):")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(angebot.mwst_betrag()))
    y -= 0.5*cm
    c.drawRightString(col_einzelpreis+1*cm, y, "Gesamtpreis:")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(angebot.gesamtpreis()))

    c.save()

def rechnung_als_pdf_speichern(rechnung, dateiname):
    c = canvas.Canvas(dateiname, pagesize=A4)
    width, height = A4
    margin = 2 * cm
    y = height - margin

    # Überschrift
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, y, f"Rechnung für {rechnung.rechnungsnummer}")
    y -= 1*cm
    c.setFont("Helvetica", 12)
    c.drawString(margin, y, f"Rechnung {rechnung.kunde}")
    c.drawString(margin+10*cm, y, f"Datum: {rechnung.datum}")
    y -= 1*cm


    # Spaltenbreite dynamisch berechnen
    col_beschreibung = width - 2*margin - 12*cm  # restlicher Platz für Beschreibung
    col_menge = margin + col_beschreibung + 1*cm
    col_einheit = col_menge + 2*cm
    col_einzelpreis = col_einheit + 3*cm
    col_gesamtpreis = col_einzelpreis + 3*cm

    # Tabellenkopf
    def tabelle_kopf():
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margin, y, "Beschreibung")
        c.drawString(col_menge, y, "Menge")
        c.drawString(col_einheit, y, "Einheit")
        c.drawString(col_einzelpreis, y, "Einzelpreis")
        c.drawString(col_gesamtpreis, y, "Gesamtpreis")
    
    tabelle_kopf()
    y -= 0.5*cm
    c.setFont("Helvetica", 10)

    # Positionen
    for pos in rechnung.positionen:
        if y < margin + 3*cm:  # Seitenumbruch
            c.showPage()
            y = height - margin
            tabelle_kopf()
            y -= 0.5*cm
            c.setFont("Helvetica", 10)

        c.drawString(margin, y, pos.beschreibung)
        c.drawRightString(col_menge+1*cm, y, str(pos.menge))
        c.drawString(col_einheit, y, pos.einheit)
        c.drawRightString(col_einzelpreis+1*cm, y, format_währung(pos.einzelpreis))
        c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(pos.gesamtpreis()))
        y -= 0.6*cm

    # Summen
    y -= 1*cm
    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(col_einzelpreis+1*cm, y, "Zwischensumme:")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(rechnung.zwischensumme()))
    y -= 0.5*cm
    c.drawRightString(col_einzelpreis+1*cm, y, f"MwSt ({rechnung.mwst_satz*100:.0f}%):")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(rechnung.mwst_betrag()))
    y -= 0.5*cm
    c.drawRightString(col_einzelpreis+1*cm, y, "Gesamtpreis:")
    c.drawRightString(col_gesamtpreis+1*cm, y, format_währung(rechnung.gesamtpreis()))

    c.save()