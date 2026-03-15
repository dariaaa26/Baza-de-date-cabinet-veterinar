import tkinter as tk
from PIL import Image, ImageTk
import subprocess

def deschide_app(nume_script):
    try:
        subprocess.Popen(["python", nume_script])
    except Exception as e:
        print("Eroare:", e)

root = tk.Tk()
root.title("Cabinet Veterinar - Meniu Principal")
root.geometry("400x500")
root.configure(bg="#ffc0c0")

bg_buton = "#468244"
hover_buton = "#d99ba0"
text_buton = "white"

# Funcții hover
def on_enter(e):
    e.widget['background'] = hover_buton

def on_leave(e):
    e.widget['background'] = bg_buton

# Încarcă și afișează logo-ul
try:
    imagine_logo = Image.open("logo.jpg").resize((100, 100))  # Redimensionează
    logo = ImageTk.PhotoImage(imagine_logo)
    tk.Label(root, image=logo, bg="#f0f8ff").pack(pady=10)
except Exception as e:
    print("Eroare încărcare logo:", e)

# Titlu
tk.Label(
    root, text="૮ ･ﻌ･ა  Alege opțiunea:", font=("Helvetica", 18, "bold"),
    fg="white", bg="#d9a0a0"
).pack(pady=10)

# Funcție pentru creare buton cu hover
def creeaza_buton(text, comanda):
    buton = tk.Button(
        root, text=text, width=30, height=2,
        bg=bg_buton, fg=text_buton,
        activebackground=hover_buton, activeforeground=text_buton,
        font=("Helvetica", 14, "bold"),
        command=comanda, cursor="hand2"
    )
    buton.bind("<Enter>", on_enter)
    buton.bind("<Leave>", on_leave)
    return buton

# Butoane
creeaza_buton("Gestionare Clienți", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_client.py")).pack(pady=5)
creeaza_buton("Gestionare Animale", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_animal.py")).pack(pady=5)
creeaza_buton("Gestionare Consultații", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_consultatie.py")).pack(pady=5)
creeaza_buton("Gestionare Tratamente", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_tratament.py")).pack(pady=5)
creeaza_buton("Gestionare Boli", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_boala.py")).pack(pady=5)
creeaza_buton("Gestionare Furnizori", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_furnizor.py")).pack(pady=5)
creeaza_buton("Gestionare Angajați", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\app_angajat.py")).pack(pady=5)
creeaza_buton("Interogari SQL", lambda: deschide_app(r"C:\Users\Leopard\Desktop\baze\baze\interogari_gui.py")).pack(pady=5)
creeaza_buton("Ieșire" , root.destroy).pack(pady=15)

root.mainloop()
