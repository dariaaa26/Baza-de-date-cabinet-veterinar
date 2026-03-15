import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# Conectare la baza de date
def connect():
     return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

# Funcții CRUD
def adauga_client():
    conn = connect()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO client (nume, prenume, telefon, email) VALUES (?, ?, ?, ?)",
                       (entry_nume.get(), entry_prenume.get(), entry_telefon.get(), entry_email.get()))
        conn.commit()
        messagebox.showinfo("Succes", "Client adăugat!")
        afiseaza_clienti()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def sterge_client():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Atenție", "Selectează un client pentru ștergere.")
        return
    id_client = tree.item(selected[0])["values"][0]
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM client WHERE id_client=?", (id_client,))
    conn.commit()
    conn.close()
    afiseaza_clienti()
    
def actualizeaza_client():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Atenție", "Selectează un client pentru actualizare.")
        return
    id_client = tree.item(selected[0])["values"][0]
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE client SET nume=?, prenume=?, telefon=?, email=? WHERE id_client=?
    """, (entry_nume.get(), entry_prenume.get(), entry_telefon.get(), entry_email.get(), id_client))
    conn.commit()
    conn.close()
    afiseaza_clienti()

def afiseaza_clienti():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM client")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

def selecteaza_client(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        entry_nume.delete(0, tk.END)
        entry_nume.insert(0, values[1])
        entry_prenume.delete(0, tk.END)
        entry_prenume.insert(0, values[2])
        entry_telefon.delete(0, tk.END)
        entry_telefon.insert(0, values[3])
        entry_email.delete(0, tk.END)
        entry_email.insert(0, values[4])

# Inițializare fereastră
root = tk.Tk()
root.title("Gestionare Clienți - Cabinet Veterinar")
root.geometry("700x550")
bg_fereastra = "#c0ffc0"
root.configure(bg=bg_fereastra)

font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "#4682B4"
culoare_text_buton = "white"

# Logo sus
frame_logo = tk.Frame(root, bg=bg_fereastra)
frame_logo.pack(anchor="nw", pady=10, padx=10)

# Formular input
frame_formular = tk.Frame(root, bg=bg_fereastra)
frame_formular.pack(pady=10)

labels = ["Nume", "Prenume", "Telefon", "Email"]
entries = []

for i, text in enumerate(labels):
    tk.Label(frame_formular, text=text, font=font_eticheta, bg=bg_fereastra).grid(row=i, column=0, padx=10, pady=5, sticky="e")
    entry = tk.Entry(frame_formular, font=font_eticheta, width=30)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries.append(entry)

entry_nume, entry_prenume, entry_telefon, entry_email = entries

# Frame pentru butoane
frame_butoane = tk.Frame(root, bg=bg_fereastra)
frame_butoane.pack(pady=10)


tk.Button(frame_butoane, text="Adaugă", width=15, bg="green", fg=culoare_text_buton,
          font=font_buton, command=adauga_client).grid(row=0, column=0, padx=10)

tk.Button(frame_butoane, text="Actualizează", width=15, bg=culoare_buton, fg=culoare_text_buton,
          font=font_buton, command=actualizeaza_client).grid(row=0, column=1, padx=10)

tk.Button(frame_butoane, text="Șterge", width=15, bg="#B22222", fg=culoare_text_buton,
          font=font_buton, command=sterge_client).grid(row=0, column=2, padx=10)

# Tabel Treeview
tree = ttk.Treeview(root, columns=("ID", "Nume", "Prenume", "Telefon", "Email"), show="headings", height=10)
for col in ("ID", "Nume", "Prenume", "Telefon", "Email"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=110)
tree.pack(padx=10, pady=15)
tree.bind("<<TreeviewSelect>>", selecteaza_client)

# Populare date
afiseaza_clienti()
root.mainloop()
