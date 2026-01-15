import tkinter as tk
from Logik.angebot import Angebot
from Logik.rechnung import Rechnung
from GUI.angebot_gui import AngebotGUI
from GUI.rechnung_gui import RechnungGUI
from GUI.kundenauswahl_gui import KundenAuswahlGUI

class StartGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rechnungsprogramm")
        self.root.geometry("600x300")
        self.root.configure(bg="#f5f5f5")

        self.title_label = tk.Label(
            self.root,
            text="Willkommen zum Rechnungsprogramm",
            font=("Helvetica", 20, "bold"),
            bg="#f5f5f5",
            fg="#333333"
        )
        self.title_label.pack(pady=40)

        self.button_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.button_frame.pack(pady=20)

        self.angebot_button = tk.Button(
            self.button_frame,
            text="Angebot erstellen",
            font=("Helvetica", 14, "bold"),
            bg="#007acc",
            fg="white",
            activebackground="#005f99",
            activeforeground="white",
            relief="flat",
            width=20,
            height=2,
            command=self.open_angebot
        )
        self.angebot_button.grid(row=0, column=0, padx=10)

        self.rechnung_button = tk.Button(
            self.button_frame,
            text="Rechnung erstellen",
            font=("Helvetica", 14, "bold"),
            bg="#007acc",
            fg="white",
            activebackground="#005f99",
            activeforeground="white",
            relief="flat",
            width=20,
            height=2,
            command=self.open_rechnung
        )
        self.rechnung_button.grid(row=0, column=1, padx=10)

        self.angebot_button.bind("<Enter>", lambda e: self.angebot_button.configure(bg="#005f99"))
        self.angebot_button.bind("<Leave>", lambda e: self.angebot_button.configure(bg="#007acc"))

        self.rechnung_button.bind("<Enter>", lambda e: self.rechnung_button.configure(bg="#005f99"))
        self.rechnung_button.bind("<Leave>", lambda e: self.rechnung_button.configure(bg="#007acc"))

    def open_angebot(self):
        dialog = KundenAuswahlGUI(self.root)
        self.root.wait_window(dialog.window)

        if not dialog.kunde:
            return

        angebot = Angebot(dialog.kunde, 0.19)
        AngebotGUI(tk.Toplevel(self.root), angebot)

    def open_rechnung(self):
        dialog = KundenAuswahlGUI(self.root)
        self.root.wait_window(dialog.window)

        if not dialog.kunde:
            return

        rechnung = Rechnung(dialog.kunde, 0.19)
        RechnungGUI(tk.Toplevel(self.root), rechnung)

