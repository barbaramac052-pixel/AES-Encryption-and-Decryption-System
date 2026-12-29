import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# CREATE MAIN APPLICATION WINDOW

window = tk.Tk()

window.title("AES ENCRYPTION & DECRYPTION SYSTEM")
window.geometry("850x780")
window.configure(bg="#101827")
window.resizable(False, False)

# APPLICATION HEADING

heading = tk.Label(
    window,
    text="AES ENCRYPTION & DECRYPTION SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#101827",
    fg="#00D4FF"
)
heading.pack(pady=20)

# PLAINTEXT INPUT SECTION

plaintext_label = tk.Label(
    window,
    text="ENTER PLAINTEXT MESSAGE:",
    font=("Arial", 12, "bold"),
    bg="#101827",
    fg="#FFFFFF"
)
plaintext_label.pack()

plaintext_entry = tk.Text(
    window,
    height=4,
    width=75,
    font=("Consolas", 11),
    bg="#1E293B",
    fg="#FFFFFF",
    insertbackground="#00D4FF",
    relief="flat",
    bd=2
)
plaintext_entry.pack(pady=8)

# SECRET KEY INPUT SECTION

key_label = tk.Label(
    window,
    text="ENTER SECRET KEY (16, 24 OR 32 BYTES):",
    font=("Arial", 12, "bold"),
    bg="#101827",
    fg="#FFFFFF"
)
key_label.pack(pady=5)

key_entry = tk.Entry(
    window,
    width=55,
    font=("Consolas", 11),
    show="*",
    bg="#1E293B",
    fg="#FFFFFF",
    insertbackground="#00D4FF",
    relief="flat",
    bd=2
)
key_entry.pack(pady=8)

# SHOW / HIDE SECRET KEY FUNCTION

def toggle_key():

    if key_entry.cget("show") == "*":
        key_entry.config(show="")
        show_key_button.config(text="HIDE KEY")

    else:
        key_entry.config(show="*")
        show_key_button.config(text="SHOW KEY")


show_key_button = tk.Button(
    window,
    text="SHOW KEY",
    command=toggle_key,
    font=("Arial", 9, "bold"),
    bg="#1E293B",
    fg="#00D4FF",
    relief="flat"
)
show_key_button.pack(pady=3)

# ENCRYPTION BUTTON

encrypt_button = tk.Button(
    window,
    text="ENCRYPT MESSAGE",
    font=("Arial", 11, "bold"),
    bg="#007BFF",
    fg="white",
    width=25,
    relief="flat"
)
encrypt_button.pack(pady=1)

# CIPHERTEXT OUTPUT SECTION

ciphertext_label = tk.Label(
    window,
    text="ENCRYPTED CIPHERTEXT:",
    font=("Arial", 12, "bold"),
    bg="#101827",
    fg="#FFFFFF"
)
ciphertext_label.pack()

ciphertext_entry = tk.Text(
    window,
    height=4,
    width=75,
    font=("Consolas", 10),
    bg="#1E293B",
    fg="#00D4FF",
    insertbackground="#00D4FF",
    relief="flat",
    bd=2
)
ciphertext_entry.pack(pady=8)

# DECRYPTION BUTTON

decrypt_button = tk.Button(
    window,
    text="DECRYPT MESSAGE",
    font=("Arial", 11, "bold"),
    bg="#198754",
    fg="white",
    width=25,
    relief="flat"
)
decrypt_button.pack(pady=15)

# DECRYPTED MESSAGE OUTPUT SECTION

decrypted_label = tk.Label(
    window,
    text="DECRYPTED ORIGINAL MESSAGE:",
    font=("Arial", 12, "bold"),
    bg="#101827",
    fg="#FFFFFF"
)
decrypted_label.pack()

decrypted_entry = tk.Text(
    window,
    height=4,
    width=75,
    font=("Consolas", 11),
    bg="#1E293B",
    fg="#FFFFFF",
    insertbackground="#00D4FF",
    relief="flat",
    bd=2
)
decrypted_entry.pack(pady=8)

# AES ENCRYPTION FUNCTION

def encrypt_message():

    # Get plaintext and secret key
    plaintext = plaintext_entry.get("1.0", "end-1c")
    secret_key = key_entry.get().encode("utf-8")

    # Validate secret key length
    if len(secret_key) not in (16, 24, 32):

        messagebox.showerror(
            "Invalid Key",
            "Key must contain 16, 24 or 32 bytes."
        )
        return

    # Check for empty plaintext
    if not plaintext:

        messagebox.showerror(
            "Error",
            "Please enter a plaintext message."
        )
        return

    try:

        # Generate a random nonce
        nonce = get_random_bytes(12)

        # Create AES-GCM encryption object
        cipher = AES.new(
            secret_key,
            AES.MODE_GCM,
            nonce=nonce
        )

        # Encrypt plaintext
        ciphertext, tag = cipher.encrypt_and_digest(
            plaintext.encode("utf-8")
        )

        # Combine nonce, authentication tag and ciphertext
        encrypted_data = nonce + tag + ciphertext

        # Encode encrypted data using Base64
        encoded_data = base64.b64encode(
            encrypted_data
        ).decode("utf-8")

        # Display encrypted message
        ciphertext_entry.delete("1.0", tk.END)
        ciphertext_entry.insert(tk.END, encoded_data)

        # Clear previous decrypted result
        decrypted_entry.delete("1.0", tk.END)

        messagebox.showinfo(
            "Success",
            "Message encrypted successfully!"
        )

    except Exception:

        messagebox.showerror(
            "Encryption Error",
            "An error occurred during encryption."
        )

# AES DECRYPTION FUNCTION

def decrypt_message():

    # Get secret key and encrypted message
    secret_key = key_entry.get().encode("utf-8")

    encrypted_data = ciphertext_entry.get(
        "1.0", "end-1c"
    ).strip()

    # Validate secret key
    if len(secret_key) not in (16, 24, 32):

        messagebox.showerror(
            "Invalid Key",
            "Key must contain 16, 24 or 32 bytes."
        )
        return

    # Check for empty ciphertext
    if not encrypted_data:

        messagebox.showerror(
            "Error",
            "Please enter or encrypt a ciphertext."
        )
        return

    try:

        # Decode Base64 ciphertext
        data = base64.b64decode(
            encrypted_data,
            validate=True
        )

        # Validate minimum encrypted data length
        if len(data) < 28:
            raise ValueError("Invalid ciphertext.")

        # Extract nonce, authentication tag and ciphertext
        nonce = data[:12]
        tag = data[12:28]
        ciphertext = data[28:]

        # Create AES-GCM decryption object
        cipher = AES.new(
            secret_key,
            AES.MODE_GCM,
            nonce=nonce
        )

        # Decrypt and verify authentication tag
        decrypted_message = cipher.decrypt_and_verify(
            ciphertext,
            tag
        ).decode("utf-8")

        # Display decrypted original message
        decrypted_entry.delete("1.0", tk.END)
        decrypted_entry.insert(
            tk.END,
            decrypted_message
        )

        messagebox.showinfo(
            "Success",
            "Message decrypted successfully!"
        )

    except Exception:

        messagebox.showerror(
            "Decryption Error",
            "Decryption failed. Check your key and ciphertext."
        )

# CLEAR ALL FIELDS FUNCTION

def clear_fields():

    plaintext_entry.delete("1.0", tk.END)
    key_entry.delete(0, tk.END)
    ciphertext_entry.delete("1.0", tk.END)
    decrypted_entry.delete("1.0", tk.END)

    # Hide the key again
    key_entry.config(show="*")
    show_key_button.config(text="SHOW KEY")

# CONNECT BUTTONS TO FUNCTIONS

encrypt_button.config(
    command=encrypt_message
)

decrypt_button.config(
    command=decrypt_message
)

# CLEAR ALL BUTTON

clear_button = tk.Button(
    window,
    text="CLEAR ALL",
    command=clear_fields,
    bg="#DC3545",
    fg="white",
    font=("Arial", 11, "bold"),
    width=25,
    relief="flat"
)
clear_button.pack(pady=10)

# START APPLICATION

window.mainloop()