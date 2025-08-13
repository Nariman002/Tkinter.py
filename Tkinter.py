import tkinter as tk
import random
import string

def generate_password():
    # Güclü şifrə üçün simvollar
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choices(characters, k=12))
    
    # Mövcud inputu təmizlə və yeni şifrəni yaz
    entry.delete(0, tk.END)
    entry.insert(0, password)

# Tkinter pəncərə
root = tk.Tk()
root.title("Random Güclü Şifrə Generatoru")
root.geometry("400x150")

# Input
entry = tk.Entry(root, font=("Arial", 14), width=25)
entry.pack(pady=10)

# Button
btn = tk.Button(root, text="Şifrə Yarat", font=("Arial", 12), command=generate_password)
btn.pack(pady=10)

root.mainloop()
