import tkinter as tk
from pynput import keyboard
import json
import os

DB_FILE = "key_data.json"

# Palette Warna Koishi
COLOR_HAT = "#2b2b2b"      
COLOR_SHIRT = "#fdf2a7"    
COLOR_SKIRT = "#1e5e4a"    
COLOR_EYE_OPEN = "#32cd32" 
COLOR_TEXT = "#4a3b2a"     

currently_pressed = set()

def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            try: return json.load(f)
            except: pass
    return {"s": 0, "d": 0, "l": 0, ";": 0}

def save_data():
    with open(DB_FILE, "w") as f:
        json.dump(counts, f)

counts = load_data()
labels = {}

def update_display(key_char):
    if key_char in counts:
        labels[key_char].config(text=f"{key_char.upper()}\n{counts[key_char]}")

def on_press(key):
    try:
        char = key.char.lower() if hasattr(key, 'char') else None
        if char in counts and char not in currently_pressed:
            currently_pressed.add(char)
            counts[char] += 1
            update_display(char)
            save_data()
            labels[char].config(bg=COLOR_EYE_OPEN, fg="white") 
    except: pass

def on_release(key):
    try:
        char = key.char.lower() if hasattr(key, 'char') else None
        if char in counts:
            if char in currently_pressed:
                currently_pressed.remove(char)
            labels[char].config(bg=COLOR_SHIRT, fg=COLOR_TEXT)
    except: pass

root = tk.Tk()
root.overrideredirect(True) # Biar bersih tanpa bar Windows
root.attributes("-topmost", True)
root.configure(bg=COLOR_SKIRT)

hat_ribbon = tk.Label(root, text=" 👒 KOISHI COUNTER ", font=("Arial", 8, "bold"), 
                      bg=COLOR_HAT, fg="white")
hat_ribbon.pack(fill=tk.X)

main_container = tk.Frame(root, bg=COLOR_SKIRT, padx=5, pady=5)
main_container.pack()

for key in counts.keys():
    # PERUBAHAN DISINI: width dihapus, diganti dengan padx agar dinamis
    lbl = tk.Label(main_container, text=f"{key.upper()}\n{counts[key]}", 
                   font=("Consolas", 12, "bold"), # Ukuran font sedikit dikecilkan (14 -> 12)
                   fg=COLOR_TEXT, bg=COLOR_SHIRT, 
                   padx=10, pady=5, # Tambah jarak kiri-kanan (padx)
                   relief="flat")
    lbl.pack(side=tk.LEFT, padx=3)
    labels[key] = lbl

footer = tk.Label(root, text="👁️‍🗨️——●——👁️‍🗨️", font=("Arial", 10), 
                  bg=COLOR_SKIRT, fg=COLOR_SHIRT)
footer.pack()

def start_move(event):
    root.x = event.x
    root.y = event.y

def do_move(event):
    x = root.winfo_x() + (event.x - root.x)
    y = root.winfo_y() + (event.y - root.y)
    root.geometry(f"+{x}+{y}")

root.bind("<ButtonPress-1>", start_move)
root.bind("<B1-Motion>", do_move)

# Klik kanan untuk reset (Hati-hati, 10 ribu bakal hilang!)
root.bind("<Button-3>", lambda e: [counts.update({k:0 for k in counts}), [update_display(k) for k in counts], save_data()])

listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()
root.mainloop()