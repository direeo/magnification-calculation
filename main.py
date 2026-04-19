import tkinter as tk
from tkinter import messagebox
import sqlite3

def init_db():
    conn = sqlite3.connect('specimens.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            specimen_size REAL,
            actual_size REAL
        )
    ''')
    conn.commit()
    conn.close()

def calculate_and_save():
    username = entry_user.get()
    try:
        micro_size = float(entry_micro.get())
        mag_power = float(entry_mag.get())
        
        if mag_power <= 0:
            messagebox.showerror("Error", "Magnification must be greater than 0")
            return

        actual_size = micro_size / mag_power
        label_result.config(text=f"Actual Size: {actual_size:.4f} mm")

        conn = sqlite3.connect('specimens.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO records (username, specimen_size, actual_size) VALUES (?, ?, ?)",
                       (username, micro_size, actual_size))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Data saved to database!")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers")
root = tk.Tk()
root.title("Specimen Calculator")
root.geometry("300x350")

tk.Label(root, text="Username:").pack(pady=5)
entry_user = tk.Entry(root)
entry_user.pack()

tk.Label(root, text="Microscope Size (mm):").pack(pady=5)
entry_micro = tk.Entry(root)
entry_micro.pack()

tk.Label(root, text="Magnification (e.g. 100):").pack(pady=5)
entry_mag = tk.Entry(root)
entry_mag.pack()

btn_calc = tk.Button(root, text="Calculate & Save", command=calculate_and_save)
btn_calc.pack(pady=20)

label_result = tk.Label(root, text="Actual Size: --", font=("Arial", 10, "bold"))
label_result.pack()

if __name__ == "__main__":
    init_db()
    root.mainloop()