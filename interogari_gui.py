import sqlite3
import tkinter as tk
from tkinter import ttk

# ======== Bază de date ========
def connect():
    return sqlite3.connect("cabinet_veterinar.db")

def run_query(query, params=()):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return rows

# ======== Afișare rezultate ========
def show_results(columns, data):
    tree.delete(*tree.get_children())
    tree["columns"] = columns
    tree["show"] = "headings"
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)
    for row in data:
        tree.insert("", tk.END, values=row)

# ======== Interogări ========
def query_1():
    data = run_query("SELECT * FROM animal WHERE nume LIKE '%a%'")
    show_results(["ID", "Data nașterii", "Rasă", "Nume", "ID Client"], data)

def query_2():
    data = run_query("""
        SELECT client.nume, client.prenume, animal.nume 
        FROM client
        JOIN animal ON client.id_client = animal.id_client
    """)
    show_results(["Nume", "Prenume", "Animal"], data)

def query_3():
    data = run_query("""
        SELECT nume, prenume FROM client 
        WHERE id_client IN (
            SELECT id_client FROM animal
            GROUP BY id_client HAVING COUNT(*) > 1
        )
    """)
    show_results(["Nume", "Prenume"], data)

def query_4():
    data = run_query("SELECT nume, LENGTH(nume) FROM client")
    show_results(["Nume", "Lungime Nume"], data)

def query_5():
    data = run_query("SELECT COUNT(*) FROM client")
    show_results(["Total Clienti"], data)

def query_6():
    data = run_query("SELECT * FROM client ORDER BY nume")
    show_results(["ID", "Nume", "Prenume", "Telefon", "Email"], data)

def query_7():
    data = run_query("SELECT * FROM angajat WHERE salariu > 5000")
    show_results(["ID", "Nume", "Prenume", "Data", "Telefon", "Email", "Funcție", "Salariu"], data)

def query_8():
    data = run_query("SELECT * FROM client LIMIT 10")
    show_results(["ID", "Nume", "Prenume", "Telefon", "Email"], data)    

def query_9():
    data = run_query("SELECT * FROM animal GROUP BY rasa")
    show_results(["Id_Animal", "Data_Nasterii", "Rasa", "Nume"], data)    

def query_10():
    data = run_query("""
        SELECT boala.nume AS BoalaNume , tratament.nume AS TratamentNume
        FROM boala
        LEFT JOIN tratament ON tratament.id_tratament = boala.id_tratament                  
    """)
    show_results(["Boala", "Tratament"], data)    


# ======== Interfață grafică ========
bg_culoare = "#000000"
font_eticheta = ("Segoe UI", 10)
font_buton = ("Segoe UI", 10, "bold")
culoare_buton = "#ff00ff"
culoare_text_buton = "white"

root = tk.Tk()
root.title("Interogări - Cabinet Veterinar")
root.geometry("800x500")
root.configure(bg=bg_culoare)

# ======= Butoane interogări =======
frame_butoane = tk.Frame(root, bg=bg_culoare)
frame_butoane.pack(pady=15)

butoane = [
    ("1. Animale cu 'a' în nume", query_1),
    ("2. Clienți + animale", query_2),
    ("3. Clienți cu >1 animal", query_3),
    ("4. Lungime nume client", query_4),
    ("5. Total Clienti", query_5),
    ("6. Clienti in ordine alfabetica", query_6),
    ("7. Angajatii care au salariul>5000", query_7),
    ("8. Lista limita 10 clienti", query_8),
    ("9. Grupare animale dupa rasa", query_9),
    ("10. Boala si tratament", query_10),    
]

for i, (text, comanda) in enumerate(butoane):
    btn = tk.Button(frame_butoane, text=text, font=font_buton,
                    bg=culoare_buton, fg=culoare_text_buton, width=22, command=comanda)
    
    btn.grid(row=i//5, column=i%5, padx=6, pady=5)

# ======= Tabel rezultate =======
tree = ttk.Treeview(root)
tree.pack(padx=20, pady=10, fill="both", expand=True)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("Treeview", font=("Segoe UI", 10), rowheight=25)

root.mainloop()
