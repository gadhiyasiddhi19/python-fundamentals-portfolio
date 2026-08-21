import tkinter as tk
from tkinter import messagebox, ttk


CONVERSIONS = {
    "Celsius to Fahrenheit": ("Celsius", "Fahrenheit"),
    "Kilometres to Miles": ("Kilometres", "Miles"),
    "INR to USD": ("INR", "USD"),
}


def convert(value, conversion):
    if conversion == "Celsius to Fahrenheit":
        return (value * 9 / 5) + 32
    if conversion == "Kilometres to Miles":
        return value * 0.621371
    return value / 83.0


def update_units(*_):
    from_unit, to_unit = CONVERSIONS[conversion_var.get()]
    from_unit_label.config(text=from_unit)
    result_var.set("Your result will appear here")
    error_var.set("")


def calculate():
    try:
        value = float(value_var.get())
        if conversion_var.get() != "Celsius to Fahrenheit" and value < 0:
            raise ValueError
    except ValueError:
        error_var.set("Enter a valid non-negative number.")
        value_entry.focus_set()
        return

    result = convert(value, conversion_var.get())
    from_unit, to_unit = CONVERSIONS[conversion_var.get()]
    result_var.set(f"{value:g} {from_unit}  =  {result:.2f} {to_unit}")
    error_var.set("")


def clear():
    value_var.set("")
    result_var.set("Your result will appear here")
    error_var.set("")
    value_entry.focus_set()


root = tk.Tk()
root.title("Convertly | Unit Converter")
root.geometry("520x560")
root.minsize(460, 500)
root.configure(bg="#f4f1ea")

style = ttk.Style()
style.theme_use("clam")
style.configure("App.TFrame", background="#f4f1ea")
style.configure("Card.TFrame", background="#fffdf8")
style.configure("Title.TLabel", background="#f4f1ea", foreground="#202a25", font=("Georgia", 28, "bold"))
style.configure("Subtitle.TLabel", background="#f4f1ea", foreground="#6c766f", font=("Segoe UI", 11))
style.configure("CardLabel.TLabel", background="#fffdf8", foreground="#68736b", font=("Segoe UI", 10, "bold"))
style.configure("Unit.TLabel", background="#fffdf8", foreground="#202a25", font=("Segoe UI", 11))
style.configure("Result.TLabel", background="#173b35", foreground="#fffdf8", font=("Georgia", 18, "bold"), padding=18)
style.configure("Primary.TButton", background="#e36f4d", foreground="white", font=("Segoe UI", 11, "bold"), padding=(20, 11), borderwidth=0)
style.map("Primary.TButton", background=[("active", "#c95738")])
style.configure("Secondary.TButton", background="#e8e4da", foreground="#344139", font=("Segoe UI", 10, "bold"), padding=(14, 10), borderwidth=0)

main = ttk.Frame(root, style="App.TFrame", padding=(34, 30))
main.pack(fill="both", expand=True)

ttk.Label(main, text="Convertly", style="Title.TLabel").pack(anchor="w")
ttk.Label(main, text="Simple conversions, clear answers.", style="Subtitle.TLabel").pack(anchor="w", pady=(4, 26))

card = ttk.Frame(main, style="Card.TFrame", padding=24)
card.pack(fill="x")

ttk.Label(card, text="CONVERSION", style="CardLabel.TLabel").pack(anchor="w")
conversion_var = tk.StringVar(value="Celsius to Fahrenheit")
conversion_menu = ttk.Combobox(card, textvariable=conversion_var, values=list(CONVERSIONS), state="readonly", font=("Segoe UI", 11))
conversion_menu.pack(fill="x", pady=(8, 22))
conversion_menu.bind("<<ComboboxSelected>>", update_units)

ttk.Label(card, text="VALUE", style="CardLabel.TLabel").pack(anchor="w")
input_row = ttk.Frame(card, style="Card.TFrame")
input_row.pack(fill="x", pady=(8, 4))
value_var = tk.StringVar()
value_entry = ttk.Entry(input_row, textvariable=value_var, font=("Segoe UI", 17))
value_entry.pack(side="left", fill="x", expand=True, ipady=7)
from_unit_label = ttk.Label(input_row, text="Celsius", style="Unit.TLabel", padding=(12, 0))
from_unit_label.pack(side="right")
error_var = tk.StringVar()
ttk.Label(card, textvariable=error_var, background="#fffdf8", foreground="#c95738", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 16))

button_row = ttk.Frame(card, style="Card.TFrame")
button_row.pack(fill="x")
ttk.Button(button_row, text="Convert", command=calculate, style="Primary.TButton").pack(side="left")
ttk.Button(button_row, text="Clear", command=clear, style="Secondary.TButton").pack(side="left", padx=(10, 0))

ttk.Label(main, text="RESULT", style="CardLabel.TLabel").pack(anchor="w", pady=(28, 8))
result_var = tk.StringVar(value="Your result will appear here")
result_frame = tk.Frame(main, bg="#173b35")
result_frame.pack(fill="x")
ttk.Label(result_frame, textvariable=result_var, style="Result.TLabel", anchor="center", justify="center").pack(fill="x")

ttk.Label(main, text="INR conversion uses a fixed rate of 83.00 INR per USD.", style="Subtitle.TLabel", wraplength=440).pack(anchor="w", pady=(18, 0))

root.bind("<Return>", lambda _event: calculate())
value_entry.focus_set()
root.mainloop()