import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

def connect():
     return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def adauga_furnizor():
    conn = connect()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO furnizor (nume_firma, telefon, email) VALUES (?, ?, ?)",
                  (entry_nume.get(), entry_telefon.get(), entry_email.get()))
        conn.commit()
        messagebox.showinfo("Succes", "Furnizor adăugat.")
        afiseaza_furnizori()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def sterge_furnizor():
    selected = tree.selection()
    if not selected:
        return
    id_furnizor = tree.item(selected[0])["values"][0]
    conn = connect()
    c = conn.cursor()
    c.execute("DELETE FROM furnizor WHERE id_furnizor=?", (id_furnizor,))
    conn.commit()
    conn.close()
    afiseaza_furnizori()

def actualizeaza_furnizor():
    selected = tree.selection()
    if not selected:
        return
    id_furnizor = tree.item(selected[0])["values"][0]
    conn = connect()
    c = conn.cursor()
    c.execute("""
        UPDATE furnizor SET nume_firma=?, telefon=?, email=? WHERE id_furnizor=?
    """, (entry_nume.get(), entry_telefon.get(), entry_email.get(), id_furnizor))
    conn.commit()
    conn.close()
    afiseaza_furnizori()

def selecteaza_furnizor(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        entry_nume.delete(0, tk.END)
        entry_nume.insert(0, values[1])
        entry_telefon.delete(0, tk.END)
        entry_telefon.insert(0, values[2])
        entry_email.delete(0, tk.END)
        entry_email.insert(0, values[3])

def afiseaza_furnizori(filtru=""):
    tree.delete(*tree.get_children())
    conn = connect()
    c = conn.cursor()
    if filtru:
        c.execute("""
            SELECT * FROM furnizor WHERE 
            LOWER(nume_firma) LIKE ? OR 
            LOWER(telefon) LIKE ? OR 
            LOWER(email) LIKE ?
        """, (f"%{filtru.lower()}%", f"%{filtru.lower()}%", f"%{filtru.lower()}%"))
    else:
        c.execute("SELECT * FROM furnizor")
    for row in c.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

def cauta_furnizor(event):
    afiseaza_furnizori(entry_cautare.get())

# Interfață
root = tk.Tk()
root.title("Gestionare Furnizori")
root.geometry("850x550")
bg_culoare = "#ffc0c0"
root.configure(bg=bg_culoare)

font_label = ("Segoe UI", 10)
font_entry = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "#4682B4"
culoare_text_buton = "white"

# Form
frame_form = tk.Frame(root, bg=bg_culoare)
frame_form.pack(pady=15)

etichete = ["Nume firmă", "Telefon", "Email"]
entries = []

for i, label in enumerate(etichete):
    tk.Label(frame_form, text=label, bg=bg_culoare, font=font_label).grid(row=i, column=0, sticky="e", padx=5, pady=3)
    entry = tk.Entry(frame_form, font=font_entry, width=30)
    entry.grid(row=i, column=1, pady=3)
    entries.append(entry)

entry_nume, entry_telefon, entry_email = entries

# Butoane
frame_butoane = tk.Frame(root, bg=bg_culoare)
frame_butoane.pack(pady=10)

tk.Button(frame_butoane, text="Adaugă", width=15, bg="green", fg=culoare_text_buton,
          font=font_buton, command=adauga_furnizor).grid(row=0, column=0, padx=10)

tk.Button(frame_butoane, text="Actualizează", width=15, bg=culoare_buton, fg=culoare_text_buton,
          font=font_buton, command=actualizeaza_furnizor).grid(row=0, column=1, padx=10)

tk.Button(frame_butoane, text="Șterge", width=15, bg="#B22222", fg=culoare_text_buton,
          font=font_buton, command=sterge_furnizor).grid(row=0, column=2, padx=10)

# Căutare
frame_cautare = tk.Frame(root, bg=bg_culoare)
frame_cautare.pack(pady=5)

tk.Label(frame_cautare, text="Caută furnizor:", font=font_label, bg=bg_culoare).pack(side="left", padx=5)
entry_cautare = tk.Entry(frame_cautare, font=font_entry, width=30)
entry_cautare.pack(side="left")
entry_cautare.bind("<KeyRelease>", cauta_furnizor)

# Tabel
tree_frame = tk.Frame(root)
tree_frame.pack(padx=15, pady=10, fill="both", expand=True)

tree = ttk.Treeview(tree_frame, columns=("ID", "Firmă", "Telefon", "Email"), show="headings")
for col in ("ID", "Firmă", "Telefon", "Email"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=200)
tree.pack(fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", selecteaza_furnizor)

# Stil tabel
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("Treeview", font=("Segoe UI", 10), rowheight=25)

afiseaza_furnizori()
root.mainloop()
