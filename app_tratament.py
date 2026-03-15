import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ======= Baza de date ========
def connect():
    return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def get_furnizori():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_furnizor, nume_firma FROM furnizor")
    result = [f"{id} - {nume}" for id, nume in c.fetchall()]
    conn.close()
    return result

# ======= Funcționalități ========
def adauga_tratament():
    conn = connect()
    c = conn.cursor()
    try:
        id_furnizor = combo_furnizor.get().split(" - ")[0]
        nume = entry_nume.get()
        pret = float(entry_pret.get())
        c.execute("INSERT INTO tratament (nume, pret, id_furnizor) VALUES (?, ?, ?)",
                  (nume, pret, id_furnizor))
        conn.commit()
        messagebox.showinfo("Succes", "Tratament adăugat.")
        afiseaza_tratamente()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def afiseaza_tratamente():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect()
    c = conn.cursor()
    c.execute("""
        SELECT t.id_tratament, t.nume, t.pret, f.nume_firma 
        FROM tratament t
        JOIN furnizor f ON t.id_furnizor = f.id_furnizor
    """)
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

# ======= Interfață grafică =========

bg_fereastra = "#ffc0c0"
font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "green"
culoare_text_buton = "white"

root = tk.Tk()
root.title("Gestionare Tratamente - Cabinet Veterinar")
root.geometry("700x500")
root.configure(bg=bg_fereastra)

# Formular input
frame_formular = tk.Frame(root, bg=bg_fereastra)
frame_formular.pack(pady=20)

tk.Label(frame_formular, text="Nume tratament", font=font_eticheta, bg=bg_fereastra).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_nume = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_nume.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Preț", font=font_eticheta, bg=bg_fereastra).grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_pret = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_pret.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Furnizor", font=font_eticheta, bg=bg_fereastra).grid(row=2, column=0, padx=10, pady=5, sticky="e")
combo_furnizor = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
combo_furnizor['values'] = get_furnizori()
combo_furnizor.grid(row=2, column=1, padx=10, pady=5)

# Buton adăugare
frame_buton = tk.Frame(root, bg=bg_fereastra)
frame_buton.pack()
btn_adauga = tk.Button(frame_buton, text="Adaugă tratament", font=font_buton,
                       bg=culoare_buton, fg=culoare_text_buton, width=25, command=adauga_tratament)
btn_adauga.pack(pady=10)

# Tabel
tree = ttk.Treeview(root, columns=("ID", "Nume", "Preț", "Furnizor"), show="headings", height=10)
for col in ("ID", "Nume", "Preț", "Furnizor"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)

tree.pack(padx=20, pady=10)

# Inițializare
afiseaza_tratamente()
root.mainloop()
