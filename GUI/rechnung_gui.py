from GUI.dokument_gui import DokumentGUI
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from Export.json import dokument_speichern, dokument_laden
from Export.PDF import rechnung_als_pdf_speichern

class RechnungGUI(DokumentGUI):
    def __init__(self, root, rechnung):
        super().__init__(root, rechnung, titel="Rechnung")

    def extra_buttons(self, frame):
        # Hilfsfunktion für Button-Styling + Hover
        def style_button(btn):
            btn.config(bg="#4a90e2", fg="white", font=("Helvetica", 10, "bold"),
                       relief="flat", activebackground="#357ABD", bd=0, width=15)
            
            def on_enter(e):
                btn['bg'] = "#357ABD"  # dunkler bei Hover
                btn['fg'] = "white"

            def on_leave(e):
                btn['bg'] = "#4a90e2"
                btn['fg'] = "white"

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

        # Speichern-Button
        btn_speichern = tk.Button(frame, text="Speichern", command=self.speichern_rechnung)
        btn_speichern.pack(side="left", padx=5)
        style_button(btn_speichern)

        # Laden-Button
        btn_laden = tk.Button(frame, text="Laden", command=self.laden_rechnung)
        btn_laden.pack(side="left", padx=5)
        style_button(btn_laden)

        # Als PDF speichern-Button
        btn_pdf = tk.Button(frame, text="Als PDF speichern", command=self.pdf_speichern)
        btn_pdf.pack(side="left", padx=5)
        style_button(btn_pdf)

    # JSON speichern
    def speichern_rechnung(self):
        dateiname = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Dateien", "*.json")])
        if dateiname:
            dokument_speichern(self.dokument, dateiname)
            messagebox.showinfo("Info", "Rechnung gespeichert!")

    # JSON laden
    def laden_rechnung(self):
        dateiname = filedialog.askopenfilename(filetypes=[("JSON Dateien", "*.json")])
        if dateiname:
            self.dokument = dokument_laden(dateiname)
            self.root.title(f"Rechnung für {self.dokument.kunde}")
            self.anzeigen()
            messagebox.showinfo("Info", "Rechnung geladen!")

    # PDF speichern
    def pdf_speichern(self):
        dateiname = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Dateien", "*.pdf")])
        if dateiname:
            rechnung_als_pdf_speichern(self.dokument, dateiname)
            messagebox.showinfo("Info", "Rechnung als PDF gespeichert!")

