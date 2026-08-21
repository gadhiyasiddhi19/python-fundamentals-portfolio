import tkinter as tk
from tkinter import messagebox, ttk


class PersonalIntroductionApp:
	def __init__(self, root):
		self.root = root
		self.root.title("Personal Introduction")
		self.root.geometry("760x520")
		self.root.minsize(640, 460)
		self.root.configure(bg="#eef3f7")

		self.fields = {}
		self._build_styles()
		self._build_layout()

	def _build_styles(self):
		style = ttk.Style()
		style.theme_use("clam")
		style.configure("App.TFrame", background="#eef3f7")
		style.configure("Card.TFrame", background="#ffffff")
		style.configure(
			"Title.TLabel",
			background="#ffffff",
			foreground="#17324d",
			font=("Segoe UI", 24, "bold"),
		)
		style.configure(
			"Subtitle.TLabel",
			background="#ffffff",
			foreground="#617386",
			font=("Segoe UI", 10),
		)
		style.configure(
			"Field.TLabel",
			background="#ffffff",
			foreground="#29445d",
			font=("Segoe UI", 10, "bold"),
		)
		style.configure("Input.TEntry", padding=9, font=("Segoe UI", 10))
		style.configure(
			"Primary.TButton",
			background="#147d92",
			foreground="#ffffff",
			font=("Segoe UI", 10, "bold"),
			padding=(18, 10),
		)
		style.map("Primary.TButton", background=[("active", "#0e6476")])
		style.configure(
			"Secondary.TButton",
			background="#e8eef2",
			foreground="#29445d",
			font=("Segoe UI", 10, "bold"),
			padding=(18, 10),
		)

	def _build_layout(self):
		container = ttk.Frame(self.root, style="App.TFrame", padding=28)
		container.pack(fill="both", expand=True)
		container.columnconfigure(0, weight=1)
		container.columnconfigure(1, weight=1)
		container.rowconfigure(1, weight=1)

		header = ttk.Frame(container, style="Card.TFrame", padding=(28, 24, 28, 18))
		header.grid(row=0, column=0, columnspan=2, sticky="ew")
		ttk.Label(header, text="PERSONAL INTRODUCTION", style="Title.TLabel").pack(anchor="w")
		ttk.Label(
			header,
			text="Tell us a little about yourself and create your profile card.",
			style="Subtitle.TLabel",
		).pack(anchor="w", pady=(5, 0))

		form = ttk.Frame(container, style="Card.TFrame", padding=28)
		form.grid(row=1, column=0, sticky="nsew", padx=(0, 10), pady=(10, 0))
		form.columnconfigure(0, weight=1)

		for row, (key, label) in enumerate(
			(("name", "Your name"), ("age", "Your age"), ("city", "Your city"),
			 ("hobby", "Your hobby"), ("language", "Programming language"))
		):
			ttk.Label(form, text=label, style="Field.TLabel").grid(
				row=row * 2, column=0, sticky="w", pady=(0, 5 if row == 0 else 4)
			)
			entry = ttk.Entry(form, style="Input.TEntry")
			entry.grid(row=row * 2 + 1, column=0, sticky="ew", pady=(0, 12))
			self.fields[key] = entry

		buttons = ttk.Frame(form, style="Card.TFrame")
		buttons.grid(row=10, column=0, sticky="e", pady=(4, 0))
		ttk.Button(buttons, text="Reset", style="Secondary.TButton", command=self.reset).pack(
			side="left", padx=(0, 8)
		)
		ttk.Button(buttons, text="Create profile", style="Primary.TButton", command=self.create_profile).pack(
			side="left"
		)

		self.preview = tk.Text(
			container,
			width=30,
			bg="#17324d",
			fg="#f4f8fa",
			insertbackground="#ffffff",
			relief="flat",
			padx=24,
			pady=24,
			font=("Consolas", 11),
			state="disabled",
		)
		self.preview.grid(row=1, column=1, sticky="nsew", padx=(10, 0), pady=(10, 0))
		self._show_placeholder()

	def _show_placeholder(self):
		self._set_preview("Your introduction will appear here.\n\nFill in the form to get started.")

	def _set_preview(self, text):
		self.preview.configure(state="normal")
		self.preview.delete("1.0", "end")
		self.preview.insert("1.0", text)
		self.preview.configure(state="disabled")

	def create_profile(self):
		values = {key: entry.get().strip() for key, entry in self.fields.items()}
		if any(not value for value in values.values()):
			messagebox.showwarning("Missing information", "Please complete every field.")
			return
		try:
			age = int(values["age"])
			if age < 0:
				raise ValueError
		except ValueError:
			messagebox.showerror("Invalid age", "Age must be a whole number of 0 or more.")
			self.fields["age"].focus_set()
			return

		self._set_preview(
			"==============================\n"
			"     PERSONAL INTRODUCTION\n"
			"==============================\n\n"
			f"Name       : {values['name']}\n"
			f"Age        : {age}\n"
			f"City       : {values['city']}\n"
			f"Hobby      : {values['hobby']}\n"
			f"Language   : {values['language']}"
		)

	def reset(self):
		for entry in self.fields.values():
			entry.delete(0, "end")
		self.fields["name"].focus_set()
		self._show_placeholder()


if __name__ == "__main__":
	root = tk.Tk()
	PersonalIntroductionApp(root)
	root.mainloop()