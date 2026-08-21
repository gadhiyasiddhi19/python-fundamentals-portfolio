import tkinter as tk
from tkinter import messagebox, ttk


CURRENT_YEAR = 2026


class CalculatorApp:
	def __init__(self, root):
		self.root = root
		self.root.title("Pocket Tools")
		self.root.geometry("820x600")
		self.root.minsize(680, 540)
		self.root.configure(bg="#edf3f0")

		style = ttk.Style()
		style.theme_use("clam")
		style.configure("TFrame", background="#edf3f0")
		style.configure("Card.TFrame", background="#fffdf8")
		style.configure("Title.TLabel", background="#193c3c", foreground="#fffdf8", font=("Georgia", 27, "bold"))
		style.configure("Subtitle.TLabel", background="#193c3c", foreground="#b8d2c9", font=("Segoe UI", 10))
		style.configure("CardTitle.TLabel", background="#fffdf8", foreground="#193c3c", font=("Segoe UI", 15, "bold"))
		style.configure("CardHint.TLabel", background="#fffdf8", foreground="#71807b", font=("Segoe UI", 9))
		style.configure("TLabel", background="#fffdf8", foreground="#374747", font=("Segoe UI", 10))
		style.configure("TEntry", padding=8, fieldbackground="#ffffff", font=("Segoe UI", 11))
		style.configure("Accent.TButton", background="#d46b45", foreground="#ffffff", borderwidth=0, padding=(16, 10), font=("Segoe UI", 10, "bold"))
		style.map("Accent.TButton", background=[("active", "#b95334")])

		header = ttk.Frame(root, padding=(32, 24, 32, 22), style="Header.TFrame")
		header.pack(fill="x")
		style.configure("Header.TFrame", background="#193c3c")
		tk.Label(header, text="POCKET TOOLS", bg="#193c3c", fg="#e8a27f", font=("Segoe UI", 9, "bold")).pack(anchor="w")
		ttk.Label(header, text="Everyday calculators", style="Title.TLabel").pack(anchor="w", pady=(4, 2))
		ttk.Label(header, text="Two useful answers, one simple workspace.", style="Subtitle.TLabel").pack(anchor="w")

		main = ttk.Frame(root, padding=(32, 24, 32, 28))
		main.pack(fill="both", expand=True)
		main.columnconfigure(0, weight=1)
		main.columnconfigure(1, weight=1)

		interest_card = ttk.Frame(main, style="Card.TFrame", padding=20)
		interest_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
		ttk.Label(interest_card, text="Simple interest", style="CardTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w")
		ttk.Label(interest_card, text="Estimate the interest earned over time.", style="CardHint.TLabel").grid(row=1, column=0, columnspan=2, sticky="w", pady=(4, 14))

		self.principal = self._field(interest_card, "Principal (Rs.)", 2)
		self.rate = self._field(interest_card, "Rate (%)", 3)
		self.time = self._field(interest_card, "Time (years)", 4)
		ttk.Button(interest_card, text="Calculate interest", style="Accent.TButton", command=self.calculate_interest).grid(row=5, column=0, columnspan=2, sticky="ew", pady=(18, 0))

		age_card = ttk.Frame(main, style="Card.TFrame", padding=20)
		age_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
		ttk.Label(age_card, text="Age calculator", style="CardTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w")
		ttk.Label(age_card, text="Find your age for the current year.", style="CardHint.TLabel").grid(row=1, column=0, columnspan=2, sticky="w", pady=(4, 14))
		self.birth_year = self._field(age_card, "Birth year", 2)
		ttk.Label(age_card, text=f"Calculated for {CURRENT_YEAR}", style="CardHint.TLabel").grid(row=3, column=0, columnspan=2, sticky="w", pady=(8, 0))
		ttk.Button(age_card, text="Calculate age", style="Accent.TButton", command=self.calculate_age).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(18, 0))

		self.result = tk.StringVar(value="Your results will appear here")
		result_frame = tk.Frame(main, bg="#e8a27f", padx=18, pady=14)
		result_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(20, 0))
		tk.Label(result_frame, textvariable=self.result, bg="#e8a27f", fg="#193c3c", font=("Segoe UI", 12, "bold"), wraplength=680).pack(anchor="w")

	@staticmethod
	def _field(parent, label, row):
		ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=5)
		entry = ttk.Entry(parent)
		entry.grid(row=row, column=1, sticky="ew", pady=5, padx=(18, 0))
		parent.columnconfigure(1, weight=1)
		return entry

	def calculate_interest(self):
		try:
			principal = float(self.principal.get())
			rate = float(self.rate.get())
			time = float(self.time.get())
			if principal < 0 or rate < 0 or time < 0:
				raise ValueError
		except ValueError:
			messagebox.showerror("Check your values", "Enter non-negative numbers for all interest fields.")
			return

		interest = (principal * rate * time) / 100
		self.result.set(f"Simple interest: Rs. {interest:,.2f}")

	def calculate_age(self):
		try:
			birth_year = int(self.birth_year.get())
			if birth_year < 0 or birth_year > CURRENT_YEAR:
				raise ValueError
		except ValueError:
			messagebox.showerror("Check your year", f"Enter a whole year between 0 and {CURRENT_YEAR}.")
			return

		age = CURRENT_YEAR - birth_year
		self.result.set(f"Your age in {CURRENT_YEAR}: {age} years")


if __name__ == "__main__":
	window = tk.Tk()
	CalculatorApp(window)
	window.mainloop()