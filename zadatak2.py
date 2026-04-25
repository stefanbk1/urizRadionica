import tkinter as tk
import re

def proveri_lozinku():
    lozinka = entry.get()

    duzina = len(lozinka)
    ima_broj = bool(re.search(r"\d", lozinka))
    ima_veliko = bool(re.search(r"[A-Z]", lozinka))
    ima_malo = bool(re.search(r"[a-z]", lozinka))
    ima_spec = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", lozinka))

    score = 0

    if duzina >= 8:
        score += 1
    if ima_broj:
        score += 1
    if ima_veliko and ima_malo:
        score += 1
    if ima_spec:
        score += 1

    # procena + saveti
    if score <= 1:
        rezultat.config(text="Weak", fg="red")
        savet.config(text="Dodaj više karaktera i kombinuj slova i brojeve.")
    elif score == 2 or score == 3:
        rezultat.config(text="Medium", fg="orange")
        savet.config(text="Pokušaj da dodaš specijalne karaktere i povećaš dužinu.")
    else:
        rezultat.config(text="Strong", fg="green")
        savet.config(text="Lozinka je jaka, ali je uvek čuvaj na sigurnom mestu.")

# GUI
root = tk.Tk()
root.title("Provera jačine lozinke")

# centriranje + veličina
sirina = 500
visina = 350

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = int((screen_width / 2) - (sirina / 2))
y = int((screen_height / 2) - (visina / 2))

root.geometry(f"{sirina}x{visina}+{x}+{y}")

# naslov
naslov = tk.Label(root, text="Unesite lozinku", font=("Arial", 14))
naslov.pack(pady=10)

# unos (sakriven kao prava lozinka)
entry = tk.Entry(root, width=30, font=("Arial", 14), show="*")
entry.pack(pady=10)

# dugme
dugme = tk.Button(root, text="Proveri", command=proveri_lozinku, font=("Arial", 12))
dugme.pack(pady=10)

# rezultat
rezultat = tk.Label(root, text="", font=("Arial", 14))
rezultat.pack(pady=10)

# savet
savet = tk.Label(root, text="", font=("Arial", 11), wraplength=400, justify="center")
savet.pack(pady=10)

root.mainloop()