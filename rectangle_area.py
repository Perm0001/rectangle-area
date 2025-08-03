import tkinter as tk
from tkinter import ttk, messagebox

def calculate_area():
    try:
        length = float(entry_length.get())
        width = float(entry_width.get())
        area = length * width
        result_var.set(f"Area = {area} sq.units")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

def clear_fields():
    entry_length.delete(0, tk.END)
    entry_width.delete(0, tk.END)
    result_var.set("Area = ")

root = tk.Tk()
root.title("Rectangle Area Calculator")
root.geometry("350x220")
root.configure(bg="#f0f4f7")

# ttk style
style = ttk.Style()
style.theme_use('clam')
style.configure('TLabel', background="#f0f4f7", font=("Arial", 12))
style.configure('TButton', font=("Arial", 12), padding=5)

# main frame
frame = ttk.Frame(root)
frame.pack(pady=20, padx=20, fill="both", expand=True)

# Length input
ttk.Label(frame, text="Length:").grid(row=0, column=0, pady=5, sticky="w")
entry_length = ttk.Entry(frame, font=("Arial", 12))
entry_length.grid(row=0, column=1, pady=5, padx=10)

# Width input
ttk.Label(frame, text="Width:").grid(row=1, column=0, pady=5, sticky="w")
entry_width = ttk.Entry(frame, font=("Arial", 12))
entry_width.grid(row=1, column=1, pady=5, padx=10)

# Buttons
btn_calc = ttk.Button(frame, text="Calculate", command=calculate_area)
btn_calc.grid(row=2, column=0, pady=10, sticky="e")

btn_clear = ttk.Button(frame, text="Clear", command=clear_fields)
btn_clear.grid(row=2, column=1, pady=10, sticky="w")

# Result label
result_var = tk.StringVar(value="Area = ")
result_label = ttk.Label(frame, textvariable=result_var, font=("Arial", 14, "bold"), foreground="#333")
result_label.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()
