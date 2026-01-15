import tkinter as tk
from tkinter import ttk, messagebox
from Utils.format import format_währung, format_zahl
from Logik.position import Position  
from GUI.kundenauswahl_gui import KundenAuswahlGUI

class DokumentGUI:
    def __init__(self, root, dokument, titel="Dokument"):
        self.root = root
        self.dokument = dokument
        self.root.title(f"{dokument.__class__.__name__} für {dokument.kunde}")
        self.root.geometry("1100x600")
        self.root.configure(bg="#f5f6fa")

        
        

        # Überschrift
        self.title_label = tk.Label(
            self.root, text=f"{titel} für {self.dokument.kunde}",
            font=("Helvetica", 18, "bold"),
            bg="#f5f6fa", fg="#222222"
        )
        self.title_label.pack(pady=15)

        # Button-Frame oben (Platz für extra Buttons)
        self.button_frame = tk.Frame(self.root, bg="#f5f6fa")
        self.button_frame.pack(pady=10)
        self.extra_buttons(self.button_frame)

        # Tabelle + Scrollbar
        self.table_frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief="groove")
        self.table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        style = ttk.Style()
        style.theme_use("default")

        # Header standard schwarz, Hover: weiß auf blau
        style.configure("Treeview.Heading",
                        font=("Helvetica", 11, "bold"),
                        background="#f0f0f0",
                        foreground="#000000")
        style.map("Treeview.Heading",
                  background=[("active", "#4a90e2")],
                  foreground=[("active", "white")])

        # Treeview-Zellen
        style.configure("Treeview", font=("Helvetica", 10), rowheight=25)

        self.tree = ttk.Treeview(
            self.table_frame,
            columns=("Beschreibung", "Menge", "Einheit", "Einzelpreis", "Gesamtpreis"),
            show="headings", style="Treeview"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")
        self.tree.pack(side="left", fill="both", expand=True)

        self.scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=self.scrollbar.set)

        # Buttons unten
        self.action_frame = tk.Frame(self.root, bg="#f5f6fa")
        self.action_frame.pack(pady=10)

        # Hilfsfunktion für Button-Styling + Hover
        def style_button(btn):
            btn.config(bg="#4a90e2", fg="white", font=("Helvetica", 10, "bold"),
                       relief="flat", activebackground="#357ABD", bd=0, width=12)
            
            def on_enter(e):
                btn['bg'] = "#357ABD"  # dunkler bei Hover
                btn['fg'] = "white"

            def on_leave(e):
                btn['bg'] = "#4a90e2"
                btn['fg'] = "white"

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

        # Buttons erstellen und stylen
        btn_hinzufuegen = tk.Button(self.action_frame, text="Hinzufügen", command=self.hinzufuegen)
        btn_hinzufuegen.pack(side="left", padx=5)
        style_button(btn_hinzufuegen)

        btn_aendern = tk.Button(self.action_frame, text="Ändern", command=self.aendern)
        btn_aendern.pack(side="left", padx=5)
        style_button(btn_aendern)

        btn_entfernen = tk.Button(self.action_frame, text="Entfernen", command=self.entfernen)
        btn_entfernen.pack(side="left", padx=5)
        style_button(btn_entfernen)

        btn_aktualisieren = tk.Button(self.action_frame, text="Aktualisieren", command=self.anzeigen)
        btn_aktualisieren.pack(side="left", padx=5)
        style_button(btn_aktualisieren)

        # Summen-Frame
        self.summe_frame = tk.Frame(self.root, bg="#e0e4e8", bd=2, relief="groove")
        self.summe_frame.pack(fill="x", side="bottom", padx=20, pady=15, ipady=5)

        self.zwischensumme_var = tk.StringVar()
        self.mwst_var = tk.StringVar()
        self.gesamtpreis_var = tk.StringVar()

        tk.Label(self.summe_frame, text="Zwischensumme:", bg="#e0e4e8", font=("Helvetica", 10, "bold")).grid(row=0, column=0, sticky="e", padx=5, pady=2)
        tk.Label(self.summe_frame, textvariable=self.zwischensumme_var, bg="#e0e4e8", font=("Helvetica", 10)).grid(row=0, column=1, sticky="e", padx=5, pady=2)

        tk.Label(self.summe_frame, text="MwSt:", bg="#e0e4e8", font=("Helvetica", 10, "bold")).grid(row=1, column=0, sticky="e", padx=5, pady=2)
        tk.Label(self.summe_frame, textvariable=self.mwst_var, bg="#e0e4e8", font=("Helvetica", 10)).grid(row=1, column=1, sticky="e", padx=5, pady=2)

        tk.Label(self.summe_frame, text="Gesamtpreis:", bg="#e0e4e8", font=("Helvetica", 12, "bold")).grid(row=2, column=0, sticky="e", padx=5, pady=2)
        tk.Label(self.summe_frame, textvariable=self.gesamtpreis_var, bg="#e0e4e8", font=("Helvetica", 12, "bold"), fg="#4a90e2").grid(row=2, column=1, sticky="e", padx=5, pady=2)

        # Anzeige initial
        self.anzeigen()

    # Platzhalter für extra Buttons (z.B. nur für Angebot/Rechnung)
    def extra_buttons(self, frame):
        pass

    # Anzeige aktualisieren
    def anzeigen(self):
        self.summen_aktualisieren()
        for row in self.tree.get_children():
            self.tree.delete(row)
        for pos in self.dokument.position_liste():
            self.tree.insert(
                "", "end", iid=pos["id"],
                values=(pos["beschreibung"], pos["menge"], pos["einheit"], format_währung(pos["einzelpreis"]), format_währung(pos["gesamtpreis"]))
            )

    def hinzufuegen(self):
        self._popup("Hinzufügen")

    def aendern(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warnung", "Keine Position ausgewählt!")
            return
        self._popup("Ändern", int(selected[0]))

    def entfernen(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warnung", "Keine Position ausgewählt!")
            return
        self.dokument.position_entfernen(int(selected[0]))
        self.anzeigen()

    def _popup(self, modus, position_id=None):
        popup = tk.Toplevel(self.root)
        popup.title(modus)
        popup.grab_set()  # Fokus auf Popup

        tk.Label(popup, text="Beschreibung:").grid(row=0, column=0, sticky="e", padx=5, pady=2)
        beschreibung_entry = tk.Entry(popup)
        beschreibung_entry.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(popup, text="Menge").grid(row=1, column=0, sticky="e", padx=5, pady=2)
        menge_entry = tk.Entry(popup)
        menge_entry.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(popup, text="Einheit:").grid(row=2, column=0, sticky="e", padx=5, pady=2)
        einheit_entry = tk.Entry(popup)
        einheit_entry.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(popup, text="Einzelpreis:").grid(row=3, column=0, sticky="e", padx=5, pady=2)
        einzelpreis_entry = tk.Entry(popup)
        einzelpreis_entry.grid(row=3, column=1, padx=5, pady=2)

        if modus == "Ändern" and position_id is not None:
            pos = next(p for p in self.dokument.positionen if p.id == position_id)
            beschreibung_entry.insert(0, pos.beschreibung)
            menge_entry.insert(0, str(pos.menge))
            einzelpreis_entry.insert(0, str(pos.einzelpreis))
            einheit_entry.insert(0, pos.einheit)

        def speichern():
            beschreibung = beschreibung_entry.get()
            einheit = einheit_entry.get()
            try:
                menge = format_zahl(menge_entry.get())
                einzelpreis = format_zahl(einzelpreis_entry.get())
            except ValueError:
                messagebox.showerror("Fehler", "Menge und Einzelpreis müssen Zahlen sein!")
                return

            if modus == "Hinzufügen":
                neue_id = max([p.id for p in self.dokument.positionen], default=0) + 1
                self.dokument.position_hinzufuegen(
                    Position(neue_id, beschreibung, menge, einheit, einzelpreis)
                )
            else:
                self.dokument.position_aendern(
                    position_id, menge=menge, einzelpreis=einzelpreis, beschreibung=beschreibung, einheit=einheit
                )

            self.anzeigen()
            popup.destroy()

        # Popup Button mit Hover
        btn_speichern = tk.Button(popup, text="Speichern", command=speichern)
        btn_speichern.grid(row=4, columnspan=2, pady=10)
        # Hover Styling
        def style_popup_button(btn):
            btn.config(bg="#4a90e2", fg="white", font=("Helvetica", 10, "bold"),
                       relief="flat", activebackground="#357ABD", bd=0, width=12)
            def on_enter(e):
                btn['bg'] = "#357ABD"
                btn['fg'] = "white"
            def on_leave(e):
                btn['bg'] = "#4a90e2"
                btn['fg'] = "white"
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
        style_popup_button(btn_speichern)

    def summen_aktualisieren(self):
        self.zwischensumme_var.set(format_währung(self.dokument.zwischensumme()))
        self.mwst_var.set(format_währung(self.dokument.mwst_betrag()))
        self.gesamtpreis_var.set(format_währung(self.dokument.gesamtpreis()))




