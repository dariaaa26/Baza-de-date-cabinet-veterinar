import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# Conectare la baza de date
def connect():
     return sqlite3.connect(r"C:\Users\Leopard\Desktop\baze\baze\cabinet_veterinar.db")

def get_clienti():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT id_client, nume || ' ' || prenume FROM client")
    clienti = c.fetchall()
    conn.close()
    return clienti


def adauga_animal():
    conn = connect()
    cursor = conn.cursor()
    try:
        id_client = combo_client.get().split(" - ")[0]
        cursor.execute("INSERT INTO animal (data_nasterii, rasa, nume, id_client) VALUES (?, ?, ?, ?)",
                       (entry_data_nasterii.get(), entry_rasa.get(), entry_nume.get(), id_client))
        conn.commit()
        messagebox.showinfo("Succes", "Animal adăugat!")
        afiseaza_animale()
    except Exception as e:
        messagebox.showerror("Eroare", str(e))
    conn.close()

def sterge_animal():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Atenție", "Selectează un animal pentru ștergere.")
        return
    id_animal = tree.item(selected[0])["values"][0]
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM animal WHERE id_animal=?", (id_animal,))
    conn.commit()
    conn.close()
    afiseaza_animale()



def afiseaza_animale():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT animal.id_animal, animal.data_nasterii, animal.rasa, animal.nume,
               client.nume || ' ' || client.prenume AS client_nume
        FROM animal
        JOIN client ON animal.id_client = client.id_client
    """)
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)
    conn.close()

def selecteaza_animal(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        entry_data_nasterii.delete(0, tk.END)
        entry_data_nasterii.insert(0, values[1])
        entry_rasa.delete(0, tk.END)
        entry_rasa.insert(0, values[2])
        entry_nume.delete(0, tk.END)
        entry_nume.insert(0, values[3])
        combo_client.set(values[4])  # nume complet client

# Inițializare fereastră
root = tk.Tk()
root.title("Gestionare Animale - Cabinet Veterinar")
root.geometry("720x560")
bg_fereastra = "#c0ffc0"
root.configure(bg=bg_fereastra)

font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "#4682B4"
culoare_text_buton = "white"

# Formular input
frame_formular = tk.Frame(root, bg=bg_fereastra)
frame_formular.pack(pady=10)

# Etichete și câmpuri
tk.Label(frame_formular, text="Data Nașterii", font=font_eticheta, bg=bg_fereastra).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_data_nasterii = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_data_nasterii.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Rasă", font=font_eticheta, bg=bg_fereastra).grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_rasa = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_rasa.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Nume", font=font_eticheta, bg=bg_fereastra).grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_nume = tk.Entry(frame_formular, font=font_eticheta, width=30)
entry_nume.grid(row=2, column=1, padx=10, pady=5)

tk.Label(frame_formular, text="Client", font=font_eticheta, bg=bg_fereastra).grid(row=3, column=0, padx=10, pady=5, sticky="e")
combo_client = ttk.Combobox(frame_formular, font=font_eticheta, width=28)
clienti = get_clienti()
combo_client['values'] = [f"{id} - {nume}" for id, nume in clienti]
combo_client.grid(row=3, column=1, padx=10, pady=5)

# Butoane
frame_butoane = tk.Frame(root, bg=bg_fereastra)
frame_butoane.pack(pady=10)

tk.Button(frame_butoane, text="Adaugă", width=15, bg="green", fg=culoare_text_buton,
          font=font_buton, command=adauga_animal).grid(row=0, column=0, padx=10)


tk.Button(frame_butoane, text="Șterge", width=15, bg="#B22222", fg=culoare_text_buton,
          font=font_buton, command=sterge_animal).grid(row=0, column=2, padx=10)

# Tabel Treeview
tree = ttk.Treeview(root, columns=("ID", "Data", "Rasă", "Nume", "Client"), show="headings", height=10)
for col in ("ID", "Data", "Rasă", "Nume", "Client"):
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)
tree.pack(padx=10, pady=15)
tree.bind("<<TreeviewSelect>>", selecteaza_animal)

# Afișare inițială
afiseaza_animale()
root.mainloop() 