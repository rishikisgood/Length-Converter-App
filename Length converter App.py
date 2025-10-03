import tkinter as tk
from tkinter import messagebox

def convert_inches_to_cm():
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{centimeters:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for inches.")

root = tk.Tk()
root.title("Inches to Centimeters Converter")

label_inches = tk.Label(root, text="Enter length in inches:")
label_inches.grid(row=0, column=0, padx=10, pady=10)

entry_inches = tk.Entry(root)
entry_inches.grid(row=0, column=1, padx=10, pady=10)

convert_button = tk.Button(root, text="Convert", command=convert_inches_to_cm)
convert_button.grid(row=1, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()