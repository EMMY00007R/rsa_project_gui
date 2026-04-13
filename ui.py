import tkinter as tk
from tkinter import messagebox
from rsa_core import generate_keys, encrypt, decrypt, reconstruct_private_key
from file_handler import save_to_file, read_from_file

public_key = None
private_key = None
cipher = None

def generate():
    global public_key, private_key
    try:
        p = int(entry_p.get())
        q = int(entry_q.get())
        public_key, private_key = generate_keys(p, q)
        label_keys.config(text=f"Public: {public_key} | Private: {private_key}")
    except:
        messagebox.showerror("Error", "Invalid input")

def do_encrypt():
    global cipher
    try:
        text = entry_text.get()
        cipher = encrypt(text, public_key)
        text_encrypted.delete(1.0, tk.END)
        text_encrypted.insert(tk.END, str(cipher))
    except:
        messagebox.showerror("Error", "Encryption failed")

def save():
    try:
        save_to_file("encrypted.txt", cipher, public_key)
        messagebox.showinfo("Saved", "Data saved to encrypted.txt")
    except:
        messagebox.showerror("Error", "Save failed")

def load_and_decrypt():
    try:
        pub, cipher_loaded = read_from_file("encrypted.txt")
        n, e = pub

        private_key_reconstructed, p, q, phi = reconstruct_private_key(n, e)

        decrypted = decrypt(cipher_loaded, private_key_reconstructed)

        text_decrypted.delete(1.0, tk.END)
        text_decrypted.insert(tk.END, decrypted)

        label_info.config(text=f"p={p}, q={q}, φ={phi}")
    except:
        messagebox.showerror("Error", "Decryption failed")

root = tk.Tk()
root.title("RSA System")

tk.Label(root, text="p:").pack()
entry_p = tk.Entry(root)
entry_p.pack()

tk.Label(root, text="q:").pack()
entry_q = tk.Entry(root)
entry_q.pack()

tk.Button(root, text="Generate Keys", command=generate).pack()

label_keys = tk.Label(root, text="")
label_keys.pack()

tk.Label(root, text="Text:").pack()
entry_text = tk.Entry(root, width=50)
entry_text.pack()

tk.Button(root, text="Encrypt", command=do_encrypt).pack()

text_encrypted = tk.Text(root, height=5)
text_encrypted.pack()

tk.Button(root, text="Save", command=save).pack()

tk.Button(root, text="Load & Decrypt", command=load_and_decrypt).pack()

text_decrypted = tk.Text(root, height=5)
text_decrypted.pack()

label_info = tk.Label(root, text="")
label_info.pack()

root.mainloop()
