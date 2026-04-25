import tkinter as tk
from colorama import init

init(autoreset=True)

def proveri_unos():
    unos = entry.get().strip().lower()
    
    if unos == "pozitivno":
        label_rezultat.config(text="Uneta je rec pozitivno", fg="green")
    elif unos == "negativno":
        label_rezultat.config(text="Uneta je rec negativno", fg="red")
    else:
        label_rezultat.config(
            text="Uneta je rec koja nije ni pozitivna ni negativna",
            fg="orange"
        )

# kreiranje prozora
root = tk.Tk()
root.title("Provera unosa")

# dimenzije prozora
sirina = 500
visina = 300

# dimenzije ekrana
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# računanje pozicije za centar
x = int((screen_width / 2) - (sirina / 2))
y = int((screen_height / 2) - (visina / 2))

# postavljanje veličine + pozicije
root.geometry(f"{sirina}x{visina}+{x}+{y}")

# unos polje
entry = tk.Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=20)

# dugme
dugme = tk.Button(root, text="Proveri", command=proveri_unos, font=("Arial", 12))
dugme.pack(pady=10)

# label za rezultat
label_rezultat = tk.Label(root, text="", font=("Arial", 12))
label_rezultat.pack(pady=20)

# pokretanje
root.mainloop()