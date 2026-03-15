import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# ======= Baza de date ========
def connect():
     return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def get_animale():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_animal, nume FROM animal")
    rez = [f"{id} - {nume}" for id, nume in c.fetchall()]
    conn.close()
    return rez

def get_boli():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_boala, nume FROM boala")
    rez = [f"{id} - {nume}" for id, nume in c.fetchall()]
    conn.close()
    return rez

def get_angajati():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_angajat, nume || ' ' || prenume FROM angajat")
    rez = [f"{id} - {nume}" for id, nume in c.fetchall()]
    conn.close()
    return rez

# ======= Funcționalități ========
def adauga_consultatie():
    conn = connect()
    c = conn.cursor()
    try:
        id_animal = combo_animal.get().split(" - ")[0]
        id_boala = combo_boala.get().split(" - ")[0]
        id_angajat = combo_angajat.get().split(" - ")[0]
        data = entry_data.get()
        c.execute("""
            INSERT INTO consultatie (data_consultatie, id_angajat, id_animal, id_boala)
            VALUES (?, ?, ?, ?)
        """, (data, id_angajat, id_animal, id_boala))
        conn.commit()
        messagebox.showinfo("Succes", "Consultație adăugată!")
        afiseaza_consultatii()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def afiseaza_consultatii():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect()
    c = conn.cursor()
    c.execute("""
        SELECT c.data_consultatie,
               a.nume,
               b.nume,
               ang.nume || ' ' || ang.prenume
        FROM consultatie c
        JOIN animal a ON c.id_animal = a.id_animal
        JOIN boala b ON c.id_boala = b.id_boala
        JOIN angajat ang ON c.id_angajat = ang.id_angajat
        ORDER BY c.data_consultatie DESC
    """)
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

# ======= Interfață grafică =========

bg_fereastra = "#c0ffc0"
font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "green"
culoare_text_buton = "white"

root = tk.Tk()
root.title("Gestionare Consultații - Cabinet Veterinar")
root.geometry("700x500")
root.configure(bg=bg_fereastra)

# Formular input
frame_formular = tk.Frame(root, bg=bg_fereastra)
frame_formular.pack(pady=20)

tk.Label(frame_formular, text="Data (YYYY-MM-DD)", font=font_eticheta, bg=bg_fereastra).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_data = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_data.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Animal", font=font_eticheta, bg=bg_fereastra).grid(row=1, column=0, padx=10, pady=5, sticky="e")
combo_animal = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
combo_animal['values'] = get_animale()
combo_animal.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Boală", font=font_eticheta, bg=bg_fereastra).grid(row=2, column=0, padx=10, pady=5, sticky="e")
combo_boala = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
combo_boala['values'] = get_boli()
combo_boala.grid(row=2, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Angajat", font=font_eticheta, bg=bg_fereastra).grid(row=3, column=0, padx=10, pady=5, sticky="e")
combo_angajat = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
combo_angajat['values'] = get_angajati()
combo_angajat.grid(row=3, column=1, padx=10, pady=5)

# Buton adăugare
frame_buton = tk.Frame(root, bg=bg_fereastra)
frame_buton.pack()
btn_adauga = tk.Button(frame_buton, text="Adaugă consultație", font=font_buton,
                       bg=culoare_buton, fg=culoare_text_buton, width=25, command=adauga_consultatie)
btn_adauga.pack(pady=10)

# Tabel
tree = ttk.Treeview(root, columns=("Data", "Animal", "Boală", "Angajat"), show="headings", height=10)
for col in ("Data", "Animal", "Boală", "Angajat"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)

tree.pack(padx=20, pady=10)

# Inițializare
afiseaza_consultatii()
root.mainloop()
