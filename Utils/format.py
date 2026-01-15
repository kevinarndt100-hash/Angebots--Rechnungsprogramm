def format_zahl(zahl):
    return float(zahl.replace(',', '.'))

def format_währung(betrag):
    return f"{betrag:,.2f} €".replace(',', 'X').replace('.', ',').replace('X', '.')