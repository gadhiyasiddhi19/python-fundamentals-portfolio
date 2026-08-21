import tkinter as tk
from tkinter import messagebox


class CalculatorApp:
    """A compact calculator for the original arithmetic operations."""

    OPERATORS = {"+", "-", "*", "/", "%", "//", "**"}

    def __init__(self, root):
        self.root = root
        self.root.title("Studio Calculator")
        self.root.geometry("390x610")
        self.root.minsize(340, 540)
        self.root.configure(bg="#101418")

        self.expression = tk.StringVar()
        self.status = tk.StringVar(value="Ready for a calculation")
        self._build_ui()
        self.root.bind("<Key>", self._handle_key)

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#101418")
        header.pack(fill="x", padx=28, pady=(26, 10))

        tk.Label(
            header,
            text="STUDIO CALCULATOR",
            bg="#101418",
            fg="#8e9aa5",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            header,
            text="Make it add up.",
            bg="#101418",
            fg="#f4f7f9",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w", pady=(4, 0))

        display = tk.Frame(self.root, bg="#1b2329", highlightthickness=1, highlightbackground="#2e3a42")
        display.pack(fill="x", padx=20, pady=(12, 20))
        tk.Label(display, textvariable=self.status, bg="#1b2329", fg="#8e9aa5", font=("Segoe UI", 9)).pack(
            anchor="e", padx=18, pady=(14, 0)
        )
        tk.Label(
            display,
            textvariable=self.expression,
            bg="#1b2329",
            fg="#f4f7f9",
            font=("Consolas", 30, "bold"),
            anchor="e",
        ).pack(fill="x", padx=18, pady=(5, 18))

        keypad = tk.Frame(self.root, bg="#101418")
        keypad.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        buttons = [
            [("C", "clear"), ("⌫", "back"), ("%", "%"), ("÷", "/")],
            [("7", "7"), ("8", "8"), ("9", "9"), ("×", "*")],
            [("4", "4"), ("5", "5"), ("6", "6"), ("−", "-")],
            [("1", "1"), ("2", "2"), ("3", "3"), ("+", "+")],
            [("0", "0"), (".", "."), ("xʸ", "**"), ("=", "equals")],
        ]
        for row_index, row in enumerate(buttons):
            keypad.rowconfigure(row_index, weight=1)
            for column_index in range(4):
                keypad.columnconfigure(column_index, weight=1)
            for column_index, (label, value) in enumerate(row):
                is_equals = value == "equals"
                is_action = value in {"clear", "back"}
                button = tk.Button(
                    keypad,
                    text=label,
                    command=lambda item=value: self._press(item),
                    bg="#e86d4f" if is_equals else "#273139" if not is_action else "#35434c",
                    fg="#101418" if is_equals else "#f4f7f9",
                    activebackground="#f28b6d" if is_equals else "#40515b",
                    activeforeground="#101418" if is_equals else "#ffffff",
                    relief="flat",
                    bd=0,
                    font=("Segoe UI", 15, "bold"),
                    cursor="hand2",
                )
                button.grid(row=row_index, column=column_index, sticky="nsew", padx=4, pady=4, ipadx=2, ipady=10)

    def _press(self, value):
        if value == "clear":
            self.expression.set("")
            self.status.set("Ready for a calculation")
        elif value == "back":
            self.expression.set(self.expression.get()[:-1])
        elif value == "equals":
            self._calculate()
        elif value in self.OPERATORS:
            self.expression.set(self.expression.get().rstrip() + f" {value} ")
            self.status.set("Enter an expression")
        else:
            self.expression.set(self.expression.get() + value)
            self.status.set("Enter an expression")

    def _calculate(self):
        expression = self.expression.get().strip()
        if not expression:
            return
        try:
            result = self._evaluate(expression)
        except (ValueError, ZeroDivisionError):
            self.status.set("That expression cannot be calculated")
            messagebox.showerror("Calculation error", "Check the numbers and operator, then try again.")
            return
        self.expression.set(self._format_result(result))
        self.status.set("Result")

    def _evaluate(self, expression):
        parts = expression.replace("×", "*").replace("÷", "/").split()
        if len(parts) != 3 or parts[1] not in self.OPERATORS:
            raise ValueError
        left, operator, right = float(parts[0]), parts[1], float(parts[2])
        if operator == "+":
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if operator == "/":
            return left / right
        if operator == "%":
            return left % right
        if operator == "//":
            return left // right
        return left**right

    @staticmethod
    def _format_result(result):
        return str(int(result)) if result == int(result) else f"{result:g}"

    def _handle_key(self, event):
        if event.keysym in {"Return", "equal"}:
            self._press("equals")
        elif event.keysym == "BackSpace":
            self._press("back")
        elif event.char in "0123456789.+-*/%":
            self._press(event.char)


if __name__ == "__main__":
    window = tk.Tk()
    CalculatorApp(window)
    window.mainloop()