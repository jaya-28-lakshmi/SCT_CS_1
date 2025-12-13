import tkinter as tk
from tkinter import ttk, messagebox

def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def encrypt_text():
    message = entry_message.get()
    try:
        shift = int(entry_shift.get())
    except ValueError:
        messagebox.showerror("Error", "Shift must be an integer!")
        return
    result = caesar_cipher(message, shift, 'encrypt')
    output_label.config(text=f"Encrypted: {result}")
    copy_button.config(state="normal")
    root.clipboard_message = result

def decrypt_text():
    message = entry_message.get()
    try:
        shift = int(entry_shift.get())
    except ValueError:
        messagebox.showerror("Error", "Shift must be an integer!")
        return
    result = caesar_cipher(message, shift, 'decrypt')
    output_label.config(text=f"Decrypted: {result}")
    copy_button.config(state="normal")
    root.clipboard_message = result

def copy_to_clipboard():
    text = getattr(root, "clipboard_message", "")
    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        messagebox.showinfo("Copied", "Message copied to clipboard!")

def clear_all():
    entry_message.delete(0, tk.END)
    entry_shift.delete(0, tk.END)
    output_label.config(text="")
    copy_button.config(state="disabled")
    root.clipboard_message = ""

root = tk.Tk()
root.title("Caesar Cipher App")
root.geometry("500x400")
root.configure(bg="#2c3e50")

style = ttk.Style()
style.configure("TLabel", foreground="white", background="#2c3e50", font=("Segoe UI", 12))
style.configure("TButton", font=("Segoe UI", 11), padding=6)

title_label = ttk.Label(root, text="Caesar Cipher Encryption Tool", font=("Segoe UI", 14, "bold"))
title_label.pack(pady=10)

ttk.Label(root, text="Enter your message:").pack()
entry_message = ttk.Entry(root, width=50)
entry_message.pack(pady=5)

ttk.Label(root, text="Enter shift value:").pack()
entry_shift = ttk.Entry(root, width=10)
entry_shift.pack(pady=5)

button_frame = tk.Frame(root, bg="#2c3e50")
button_frame.pack(pady=10)

ttk.Button(button_frame, text="Encrypt", command=encrypt_text).grid(row=0, column=0, padx=10)
ttk.Button(button_frame, text="Decrypt", command=decrypt_text).grid(row=0, column=1, padx=10)
ttk.Button(button_frame, text="Clear", command=clear_all).grid(row=0, column=2, padx=10)

output_label = ttk.Label(root, text="", foreground="cyan", wraplength=400)
output_label.pack(pady=20)

copy_button = ttk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, state="disabled")
copy_button.pack(pady=5)

root.mainloop()