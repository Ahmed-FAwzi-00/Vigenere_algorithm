import tkinter as tk
from tkinter import messagebox
from vigenere import encrypt, decrypt


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Vigenere Cipher")
        self.geometry("460x440")

        tk.Label(self, text="Key").pack(anchor="w", padx=10, pady=(10, 0))
        self.key = tk.Entry(self, font=("Arial", 12))
        self.key.pack(fill="x", padx=10)

        tk.Label(self, text="Input text").pack(anchor="w", padx=10, pady=(10, 0))
        self.inp = tk.Text(self, height=6, font=("Arial", 12))
        self.inp.pack(fill="x", padx=10)

        btns = tk.Frame(self)
        btns.pack(pady=10)
        tk.Button(btns, text="Encrypt", width=12, command=lambda: self.run(encrypt)).pack(side="left", padx=5)
        tk.Button(btns, text="Decrypt", width=12, command=lambda: self.run(decrypt)).pack(side="left", padx=5)
        tk.Button(btns, text="Clear", width=12, command=self.clear).pack(side="left", padx=5)

        tk.Label(self, text="Output").pack(anchor="w", padx=10)
        self.out = tk.Text(self, height=6, font=("Arial", 12))
        self.out.pack(fill="x", padx=10)

    def run(self, func):
        try:
            result = func(self.inp.get("1.0", "end-1c"), self.key.get())
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return
        self.out.delete("1.0", "end")
        self.out.insert("1.0", result)

    def clear(self):
        self.inp.delete("1.0", "end")
        self.out.delete("1.0", "end")


if __name__ == "__main__":
    App().mainloop()