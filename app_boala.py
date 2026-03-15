import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ======= Baza de date ========
def connect():
    return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def get_tratamente():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_tratament, nume FROM tratament")
    result = [f"{id} - {nume}" for id, nume in c.fetchall()]
    conn.close()
    return result

def adauga_boala():
    conn = connect()
    c = conn.cursor()
    try:
        id_tratament = combo_tratament.get().split(" - ")[0]
        c.execute("INSERT INTO boala (nume, id_tratament) VALUES (?, ?)",
                  (entry_nume.get(), id_tratament))
        conn.commit()
        messagebox.showinfo("Succes", "Boală adăugată.")
        afiseaza_boli()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def afiseaza_boli():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect()
    c = conn.cursor()
    c.execute("""
        SELECT b.id_boala, b.nume, t.nume 
        FROM boala b
        JOIN tratament t ON b.id_tratament = t.id_tratament
    """)
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

# ======= Interfață grafică =========

# Stiluri consistente
bg_fereastra = "#c0ffc0"
font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "green"
culoare_text_buton = "white"

# Fereastra principală
root = tk.Tk()
root.title("Gestionare Boli - Cabinet Veterinar")
root.geometry("600x450")
root.configure(bg=bg_fereastra)

# Formular input
frame_formular = tk.Frame(root, bg=bg_fereastra)
frame_formular.pack(pady=20)

tk.Label(frame_formular, text="Nume boală", font=font_eticheta, bg=bg_fereastra).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_nume = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_nume.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Tratament", font=font_eticheta, bg=bg_fereastra).grid(row=1, column=0, padx=10, pady=5, sticky="e")
combo_tratament = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
combo_tratament['values'] = get_tratamente()
combo_tratament.grid(row=1, column=1, padx=10, pady=5)

# Buton adăugare
frame_buton = tk.Frame(root, bg=bg_fereastra)
frame_buton.pack()
btn_adauga = tk.Button(frame_buton, text="Adaugă boală", font=font_buton, bg=culoare_buton,
                       fg=culoare_text_buton, width=20, command=adauga_boala)
btn_adauga.pack(pady=10)

# Tabel
tree = ttk.Treeview(root, columns=("ID", "Boală", "Tratament"), show="headings", height=10)
for col in ("ID", "Boală", "Tratament"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)

tree.pack(padx=10, pady=15)

# Inițializare
afiseaza_boli()
root.mainloop()
