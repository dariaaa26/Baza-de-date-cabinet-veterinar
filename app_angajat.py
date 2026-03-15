import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

def connect():
    return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def adauga_angajat():
    conn = connect()
    c = conn.cursor()
    try:
        c.execute("""
            INSERT INTO angajat (nume, prenume, data_nasterii, telefon, email, functie, salariu)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (entry_nume.get(), entry_prenume.get(), entry_data.get(),
              entry_telefon.get(), entry_email.get(), entry_functie.get(), entry_salariu.get()))
        conn.commit()
        messagebox.showinfo("Succes", "Angajat adăugat.")
        afiseaza_angajati()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def sterge_angajat():
    selected = tree.selection()
    if not selected:
        return
    id_angajat = tree.item(selected[0])["values"][0]
    conn = connect()
    c = conn.cursor()
    c.execute("DELETE FROM angajat WHERE id_angajat=?", (id_angajat,))
    conn.commit()
    conn.close()
    afiseaza_angajati()

def actualizeaza_angajat():
    selected = tree.selection()
    if not selected:
        return
    id_angajat = tree.item(selected[0])["values"][0]
    conn = connect()
    c = conn.cursor()
    c.execute("""
        UPDATE angajat SET nume=?, prenume=?, data_nasterii=?, telefon=?, email=?, functie=?, salariu=?
        WHERE id_angajat=?
    """, (entry_nume.get(), entry_prenume.get(), entry_data.get(),
          entry_telefon.get(), entry_email.get(), entry_functie.get(), entry_salariu.get(), id_angajat))
    conn.commit()
    conn.close()
    afiseaza_angajati()

def selecteaza_angajat(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        entry_nume.delete(0, tk.END)
        entry_nume.insert(0, values[1])
        entry_prenume.delete(0, tk.END)
        entry_prenume.insert(0, values[2])
        entry_data.delete(0, tk.END)
        entry_data.insert(0, values[3])
        entry_telefon.delete(0, tk.END)
        entry_telefon.insert(0, values[4])
        entry_email.delete(0, tk.END)
        entry_email.insert(0, values[5])
        entry_functie.delete(0, tk.END)
        entry_functie.insert(0, values[6])
        entry_salariu.delete(0, tk.END)
        entry_salariu.insert(0, values[7])

def afiseaza_angajati(filtru=""):
    tree.delete(*tree.get_children())
    conn = connect()
    c = conn.cursor()
    if filtru:
        c.execute("""
            SELECT * FROM angajat WHERE 
            LOWER(nume) LIKE ? OR 
            LOWER(prenume) LIKE ? OR 
            LOWER(functie) LIKE ?
        """, (f"%{filtru.lower()}%", f"%{filtru.lower()}%", f"%{filtru.lower()}%"))
    else:
        c.execute("SELECT * FROM angajat")
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

def cauta_angajati(event):
    afiseaza_angajati(entry_cautare.get())

# ======== Interfață grafică ========
bg_culoare = "#c0ffc0"
font_label = ("Segoe UI", 10)
font_entry = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "#4682B4"
culoare_text_buton = "white"

root = tk.Tk()
root.title("Gestionare Angajați")
root.geometry("950x650")
root.configure(bg=bg_culoare)

frame_form = tk.Frame(root, bg=bg_culoare)
frame_form.pack(pady=15)

etichete = ["Nume", "Prenume", "Data nașterii", "Telefon", "Email", "Funcție", "Salariu"]
entries = []

for i, label in enumerate(etichete):
    tk.Label(frame_form, text=label, bg=bg_culoare, font=font_label).grid(row=i, column=0, sticky="e", pady=3, padx=5)
    entry = tk.Entry(frame_form, font=font_entry, width=30)
    entry.grid(row=i, column=1, pady=3)
    entries.append(entry)

entry_nume, entry_prenume, entry_data, entry_telefon, entry_email, entry_functie, entry_salariu = entries

frame_butoane = tk.Frame(root, bg=bg_culoare)
frame_butoane.pack(pady=10)

tk.Button(frame_butoane, text="Adaugă", width=15, bg="green", fg=culoare_text_buton,
          font=font_buton, command=adauga_angajat).grid(row=0, column=0, padx=10)

tk.Button(frame_butoane, text="Actualizează", width=15, bg=culoare_buton, fg=culoare_text_buton,
          font=font_buton, command=actualizeaza_angajat).grid(row=0, column=1, padx=10)

tk.Button(frame_butoane, text="Șterge", width=15, bg="#B22222", fg=culoare_text_buton,
          font=font_buton, command=sterge_angajat).grid(row=0, column=2, padx=10)

# ======== Căutare ========
frame_cautare = tk.Frame(root, bg=bg_culoare)
frame_cautare.pack(pady=5)
tk.Label(frame_cautare, text="Caută angajat:", font=font_label, bg=bg_culoare).pack(side="left", padx=5)
entry_cautare = tk.Entry(frame_cautare, font=font_entry, width=30)
entry_cautare.pack(side="left")
entry_cautare.bind("<KeyRelease>", cauta_angajati)

# ======== Tabel Treeview ========
tree_frame = tk.Frame(root)
tree_frame.pack(padx=15, pady=10, fill="both", expand=True)

tree = ttk.Treeview(tree_frame, columns=("ID", "Nume", "Prenume", "Data", "Telefon", "Email", "Funcție", "Salariu"),
                    show="headings")
for col in ("ID", "Nume", "Prenume", "Data", "Telefon", "Email", "Funcție", "Salariu"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=100)

tree.pack(fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", selecteaza_angajat)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("Treeview", font=("Segoe UI", 10), rowheight=25)

afiseaza_angajati()
root.mainloop()
