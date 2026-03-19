"""
╔══════════════════════════════════════════════════════════════╗
║           GESTIONALE GOMME — Interfaccia Grafica             ║
║           Tkinter — zero installazioni necessarie            ║
╚══════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

# ── File dove salviamo i dati ────────────────────────────────
DATA_FILE = os.path.join(os.path.expanduser("~"), "Desktop", "Gomme", "inventario_gomme.json")
os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

# ═══════════════════════════════════════════════════════════════
#  GESTIONE DATI
# ═══════════════════════════════════════════════════════════════

def carica_inventario() -> dict:
    """Carica l'inventario dal file JSON."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def salva_inventario(inventario: dict):
    """Salva l'inventario nel file JSON."""
    with open(DATA_FILE, "w") as f:
        json.dump(inventario, f, indent=2)


# ═══════════════════════════════════════════════════════════════
#  APPLICAZIONE PRINCIPALE
# ═══════════════════════════════════════════════════════════════

class GestionaleGomme:
    def __init__(self, root):
        self.root = root
        self.root.title("🔧 Gestionale Gomme")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        # Carica dati
        self.inventario = carica_inventario()

        # Costruisci interfaccia
        self._build_header()
        self._build_tabs()

    # ── Header ───────────────────────────────────────────────
    def _build_header(self):
        header = tk.Frame(self.root, bg="#313244", pady=15)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🔧  GESTIONALE GOMME",
            font=("Arial", 20, "bold"),
            bg="#313244",
            fg="#cdd6f4"
        ).pack()

        self.lbl_totale = tk.Label(
            header,
            text=self._testo_totale(),
            font=("Arial", 10),
            bg="#313244",
            fg="#a6adc8"
        )
        self.lbl_totale.pack()

    def _testo_totale(self) -> str:
        totale = sum(v["quantita"] for v in self.inventario.values())
        misure = len(self.inventario)
        return f"{misure} misure diverse  •  {totale} gomme in magazzino"

    def _aggiorna_totale(self):
        self.lbl_totale.config(text=self._testo_totale())

    # ── Tabs ─────────────────────────────────────────────────
    def _build_tabs(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "TNotebook",
            background="#1e1e2e",
            borderwidth=0
        )
        style.configure(
            "TNotebook.Tab",
            background="#313244",
            foreground="#cdd6f4",
            padding=[20, 8],
            font=("Arial", 11, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#89b4fa")],
            foreground=[("selected", "#1e1e2e")]
        )

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=15, pady=15)

        # Tab 1 — Aggiungi
        self.frame_aggiungi = tk.Frame(self.tabs, bg="#1e1e2e")
        self.tabs.add(self.frame_aggiungi, text="➕  Aggiungi")
        self._build_tab_aggiungi()

        # Tab 2 — Inventario / Cerca
        self.frame_inventario = tk.Frame(self.tabs, bg="#1e1e2e")
        self.tabs.add(self.frame_inventario, text="🔍  Inventario")
        self._build_tab_inventario()

        # Tab 3 — Vendi / Elimina
        self.frame_vendi = tk.Frame(self.tabs, bg="#1e1e2e")
        self.tabs.add(self.frame_vendi, text="🛒  Vendi")
        self._build_tab_vendi()

    # ══════════════════════════════════════════════════════════
    #  TAB 1 — AGGIUNGI GOMME
    # ══════════════════════════════════════════════════════════
    def _build_tab_aggiungi(self):
        f = self.frame_aggiungi

        tk.Label(f, text="Aggiungi gomme al magazzino",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=(20, 15))

        # Frame form
        form = tk.Frame(f, bg="#313244", padx=30, pady=25)
        form.pack(padx=40, pady=5, fill="x")

        # Misura
        tk.Label(form, text="Misura gomma:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=0, column=0, sticky="w", pady=8)
        self.entry_misura_add = tk.Entry(form, font=("Arial", 12), width=20,
                                          bg="#45475a", fg="#cdd6f4",
                                          insertbackground="white", relief="flat")
        self.entry_misura_add.grid(row=0, column=1, padx=15, pady=8)
        tk.Label(form, text='es. 205/55 R16', font=("Arial", 9),
                 bg="#313244", fg="#6c7086").grid(row=0, column=2, sticky="w")

        # Quantità
        tk.Label(form, text="Quantità:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=1, column=0, sticky="w", pady=8)
        self.entry_qty_add = tk.Entry(form, font=("Arial", 12), width=20,
                                       bg="#45475a", fg="#cdd6f4",
                                       insertbackground="white", relief="flat")
        self.entry_qty_add.grid(row=1, column=1, padx=15, pady=8)

        # Prezzo (opzionale)
        tk.Label(form, text="Prezzo (€):", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=2, column=0, sticky="w", pady=8)
        self.entry_prezzo_add = tk.Entry(form, font=("Arial", 12), width=20,
                                          bg="#45475a", fg="#cdd6f4",
                                          insertbackground="white", relief="flat")
        self.entry_prezzo_add.grid(row=2, column=1, padx=15, pady=8)
        tk.Label(form, text='opzionale', font=("Arial", 9),
                 bg="#313244", fg="#6c7086").grid(row=2, column=2, sticky="w")

        # Bottone
        tk.Button(
            f, text="➕  AGGIUNGI AL MAGAZZINO",
            font=("Arial", 12, "bold"),
            bg="#a6e3a1", fg="#1e1e2e",
            relief="flat", padx=20, pady=10,
            cursor="hand2",
            command=self._aggiungi_gomma
        ).pack(pady=20)

        # Messaggio feedback
        self.lbl_feedback_add = tk.Label(f, text="", font=("Arial", 10),
                                          bg="#1e1e2e", fg="#a6e3a1")
        self.lbl_feedback_add.pack()

    def _aggiungi_gomma(self):
        misura = self.entry_misura_add.get().strip().upper()
        qty_str = self.entry_qty_add.get().strip()
        prezzo_str = self.entry_prezzo_add.get().strip()

        # Validazione
        if not misura:
            messagebox.showerror("Errore", "Inserisci la misura della gomma!")
            return
        if not qty_str.isdigit() or int(qty_str) <= 0:
            messagebox.showerror("Errore", "Inserisci una quantità valida!")
            return

        qty = int(qty_str)
        prezzo = float(prezzo_str) if prezzo_str else 0.0

        # Aggiorna inventario
        if misura in self.inventario:
            self.inventario[misura]["quantita"] += qty
        else:
            self.inventario[misura] = {
                "quantita": qty,
                "prezzo":   prezzo,
                "aggiunto": datetime.now().strftime("%d/%m/%Y")
            }

        salva_inventario(self.inventario)
        self._aggiorna_totale()
        self._aggiorna_tabella()

        # Feedback
        self.lbl_feedback_add.config(
            text=f"✔  {qty} gomme {misura} aggiunte al magazzino!"
        )

        # Pulisci campi
        self.entry_misura_add.delete(0, tk.END)
        self.entry_qty_add.delete(0, tk.END)
        self.entry_prezzo_add.delete(0, tk.END)

    # ══════════════════════════════════════════════════════════
    #  TAB 2 — INVENTARIO / CERCA
    # ══════════════════════════════════════════════════════════
    def _build_tab_inventario(self):
        f = self.frame_inventario

        tk.Label(f, text="Inventario magazzino",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=(20, 10))

        # Barra di ricerca
        cerca_frame = tk.Frame(f, bg="#1e1e2e")
        cerca_frame.pack(fill="x", padx=40, pady=5)

        tk.Label(cerca_frame, text="🔍 Cerca misura:",
                 font=("Arial", 11), bg="#1e1e2e", fg="#cdd6f4").pack(side="left")

        self.entry_cerca = tk.Entry(cerca_frame, font=("Arial", 11), width=20,
                                     bg="#45475a", fg="#cdd6f4",
                                     insertbackground="white", relief="flat")
        self.entry_cerca.pack(side="left", padx=10)
        self.entry_cerca.bind("<KeyRelease>", lambda e: self._aggiorna_tabella())

        tk.Button(
            cerca_frame, text="Tutti",
            font=("Arial", 10), bg="#313244", fg="#cdd6f4",
            relief="flat", padx=10, cursor="hand2",
            command=self._reset_cerca
        ).pack(side="left")

        # Tabella
        cols = ("Misura", "Quantità", "Prezzo €", "Aggiunto il")
        self.tree = ttk.Treeview(f, columns=cols, show="headings", height=12)

        style = ttk.Style()
        style.configure("Treeview",
                        background="#313244",
                        foreground="#cdd6f4",
                        fieldbackground="#313244",
                        font=("Arial", 11),
                        rowheight=30)
        style.configure("Treeview.Heading",
                        background="#45475a",
                        foreground="#89b4fa",
                        font=("Arial", 11, "bold"))
        style.map("Treeview", background=[("selected", "#89b4fa")],
                  foreground=[("selected", "#1e1e2e")])

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=160)

        self.tree.pack(padx=40, pady=10, fill="both")
        self._aggiorna_tabella()

    def _aggiorna_tabella(self):
        filtro = self.entry_cerca.get().strip().upper() if hasattr(self, "entry_cerca") else ""

        for row in self.tree.get_children():
            self.tree.delete(row)

        for misura, dati in sorted(self.inventario.items()):
            if filtro and filtro not in misura:
                continue
            prezzo = f"{dati['prezzo']:.2f}" if dati.get("prezzo") else "—"
            self.tree.insert("", "end", values=(
                misura,
                dati["quantita"],
                prezzo,
                dati.get("aggiunto", "—")
            ))

    def _reset_cerca(self):
        self.entry_cerca.delete(0, tk.END)
        self._aggiorna_tabella()

    # ══════════════════════════════════════════════════════════
    #  TAB 3 — VENDI / ELIMINA
    # ══════════════════════════════════════════════════════════
    def _build_tab_vendi(self):
        f = self.frame_vendi

        tk.Label(f, text="Registra vendita",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=(20, 15))

        form = tk.Frame(f, bg="#313244", padx=30, pady=25)
        form.pack(padx=40, pady=5, fill="x")

        # Misura
        tk.Label(form, text="Misura gomma:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=0, column=0, sticky="w", pady=8)
        self.entry_misura_vendi = tk.Entry(form, font=("Arial", 12), width=20,
                                            bg="#45475a", fg="#cdd6f4",
                                            insertbackground="white", relief="flat")
        self.entry_misura_vendi.grid(row=0, column=1, padx=15, pady=8)

        # Quantità venduta
        tk.Label(form, text="Quantità venduta:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=1, column=0, sticky="w", pady=8)
        self.entry_qty_vendi = tk.Entry(form, font=("Arial", 12), width=20,
                                         bg="#45475a", fg="#cdd6f4",
                                         insertbackground="white", relief="flat")
        self.entry_qty_vendi.grid(row=1, column=1, padx=15, pady=8)

        # Bottoni
        btn_frame = tk.Frame(f, bg="#1e1e2e")
        btn_frame.pack(pady=20)

        tk.Button(
            btn_frame, text="🛒  REGISTRA VENDITA",
            font=("Arial", 12, "bold"),
            bg="#f38ba8", fg="#1e1e2e",
            relief="flat", padx=20, pady=10,
            cursor="hand2",
            command=self._vendi_gomma
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame, text="🗑️  ELIMINA MISURA",
            font=("Arial", 12, "bold"),
            bg="#fab387", fg="#1e1e2e",
            relief="flat", padx=20, pady=10,
            cursor="hand2",
            command=self._elimina_misura
        ).pack(side="left", padx=10)

        # Feedback
        self.lbl_feedback_vendi = tk.Label(f, text="", font=("Arial", 10),
                                            bg="#1e1e2e", fg="#f38ba8")
        self.lbl_feedback_vendi.pack()

    def _vendi_gomma(self):
        misura = self.entry_misura_vendi.get().strip().upper()
        qty_str = self.entry_qty_vendi.get().strip()

        if not misura:
            messagebox.showerror("Errore", "Inserisci la misura!")
            return
        if not qty_str.isdigit() or int(qty_str) <= 0:
            messagebox.showerror("Errore", "Inserisci una quantità valida!")
            return
        if misura not in self.inventario:
            messagebox.showerror("Errore", f"Misura {misura} non trovata in magazzino!")
            return

        qty = int(qty_str)
        disponibili = self.inventario[misura]["quantita"]

        if qty > disponibili:
            messagebox.showerror("Errore",
                f"Hai solo {disponibili} gomme {misura} in magazzino!")
            return

        self.inventario[misura]["quantita"] -= qty

        # Se arriva a 0 chiedi se eliminare
        if self.inventario[misura]["quantita"] == 0:
            if messagebox.askyesno("Magazzino vuoto",
                f"Le gomme {misura} sono esaurite. Rimuoverle dall'inventario?"):
                del self.inventario[misura]

        salva_inventario(self.inventario)
        self._aggiorna_totale()
        self._aggiorna_tabella()

        self.lbl_feedback_vendi.config(
            text=f"✔  Vendita registrata: {qty} gomme {misura}",
            fg="#a6e3a1"
        )

        self.entry_misura_vendi.delete(0, tk.END)
        self.entry_qty_vendi.delete(0, tk.END)

    def _elimina_misura(self):
        misura = self.entry_misura_vendi.get().strip().upper()

        if not misura:
            messagebox.showerror("Errore", "Inserisci la misura da eliminare!")
            return
        if misura not in self.inventario:
            messagebox.showerror("Errore", f"Misura {misura} non trovata!")
            return

        if messagebox.askyesno("Conferma",
                f"Eliminare completamente la misura {misura} dall'inventario?"):
            del self.inventario[misura]
            salva_inventario(self.inventario)
            self._aggiorna_totale()
            self._aggiorna_tabella()

            self.lbl_feedback_vendi.config(
                text=f"✔  Misura {misura} eliminata dall'inventario",
                fg="#f38ba8"
            )
            self.entry_misura_vendi.delete(0, tk.END)


# ═══════════════════════════════════════════════════════════════
#  AVVIO
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    root = tk.Tk()
    app = GestionaleGomme(root)
    root.mainloop()
