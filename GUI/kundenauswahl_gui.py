import tkinter as tk
from tkinter import ttk, messagebox
from Utils.kunden_verwalten import lade_kunden, kunden_hinzufuegen

class KundenAuswahlGUI:
    def __init__(self, root):
        self.root = root
        self.kunde = None

        self.window = tk.Toplevel(root)
        self.window.title("Kunde auswählen")
        self.window.geometry("400x200")
        self.window.grab_set()

        tk.Label(
            self.window,
            text="Kunde auswählen oder neu anlegen",
            font=("Helvetica", 12, "bold")
        ).pack(pady=10)

        self.kunden = lade_kunden()

        self.combo = ttk.Combobox(
            self.window,
            values=self.kunden,
            state="readonly",
            width=35
        )
        self.combo.pack(pady=5)

        tk.Label(self.window, text="Neuer Kunde:").pack(pady=(10, 0))
        self.entry = tk.Entry(self.window, width=38)
        self.entry.pack()

        btn_frame = tk.Frame(self.window)
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame, text="Abbrechen",
            command=self.window.destroy
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame, text="OK",
            command=self.bestaetigen
        ).pack(side="left", padx=5)

    def bestaetigen(self):
        neuer_kunde = self.entry.get().strip()
        ausgewaehlt = self.combo.get().strip()

        if neuer_kunde:
            self.kunde = neuer_kunde
            kunden_hinzufuegen(neuer_kunde)
        elif ausgewaehlt:
            self.kunde = ausgewaehlt
        else:
            messagebox.showwarning("Hinweis", "Bitte einen Kunden auswählen oder eingeben.")
            return

        self.window.destroy()

