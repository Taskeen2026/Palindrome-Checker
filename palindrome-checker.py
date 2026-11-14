import tkinter as tk


def is_palindrome(text):
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def check():
    text = entry.get().strip()
    if not text:
        result.config(text="Pehle kuch likho", fg="orange")
    elif is_palindrome(text):
        result.config(text="Palindrome hai ✅", fg="green")
    else:
        result.config(text="Palindrome nahi hai ❌", fg="red")


def clear():
    entry.delete(0, tk.END)
    result.config(text="")
    entry.focus()


root = tk.Tk()
root.title("Palindrome Checker")
root.geometry("360x260")
root.resizable(False, False)
root.configure(bg="#222831")

tk.Label(root, text="Palindrome Checker", font=("Arial", 18, "bold"),
         bg="#222831", fg="white").pack(pady=15)

entry = tk.Entry(root, font=("Arial", 16), justify="center", width=22)
entry.pack(pady=5)
entry.focus()
entry.bind("<Return>", lambda e: check())

frame = tk.Frame(root, bg="#222831")
frame.pack(pady=15)

tk.Button(frame, text="Check", font=("Arial", 13, "bold"), width=10,
          bg="#00ADB5", fg="white", command=check).grid(row=0, column=0, padx=8)
tk.Button(frame, text="Clear", font=("Arial", 13, "bold"), width=10,
          bg="#EEEEEE", command=clear).grid(row=0, column=1, padx=8)

result = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#222831")
result.pack(pady=10)

root.mainloop()