"""
Simple Calculator
Author: SEJ
A desktop calculator app that performs addition, subtraction, multiplication, and division.
"""

import tkinter as tk
from tkinter import messagebox


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SEJ Calculator")
        self.root.geometry("360x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        self._build_ui()

    def _build_ui(self):
        title_label = tk.Label(
            self.root,
            text="Simple Calculator",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title_label.pack(pady=(14, 0))

        subtitle_label = tk.Label(
            self.root,
            text="by SEJ",
            font=("Segoe UI", 10, "italic"),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        subtitle_label.pack(pady=(0, 10))

        display_frame = tk.Frame(self.root, bg="#313244", bd=0, highlightthickness=0)
        display_frame.pack(padx=16, pady=(0, 12), fill="x")

        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Consolas", 24),
            justify="right",
            bd=0,
            bg="#313244",
            fg="#f5e0dc",
            readonlybackground="#313244",
            state="readonly",
            relief="flat",
        )
        self.display.pack(ipady=14, padx=10, fill="x")

        buttons_frame = tk.Frame(self.root, bg="#1e1e2e")
        buttons_frame.pack(padx=16, pady=4, fill="both", expand=True)

        buttons = [
            ("C", 0, 0, "#f38ba8", "#1e1e2e"),
            ("⌫", 0, 1, "#fab387", "#1e1e2e"),
            ("÷", 0, 2, "#89b4fa", "#1e1e2e"),
            ("×", 0, 3, "#89b4fa", "#1e1e2e"),
            ("7", 1, 0, "#45475a", "#cdd6f4"),
            ("8", 1, 1, "#45475a", "#cdd6f4"),
            ("9", 1, 2, "#45475a", "#cdd6f4"),
            ("-", 1, 3, "#89b4fa", "#1e1e2e"),
            ("4", 2, 0, "#45475a", "#cdd6f4"),
            ("5", 2, 1, "#45475a", "#cdd6f4"),
            ("6", 2, 2, "#45475a", "#cdd6f4"),
            ("+", 2, 3, "#89b4fa", "#1e1e2e"),
            ("1", 3, 0, "#45475a", "#cdd6f4"),
            ("2", 3, 1, "#45475a", "#cdd6f4"),
            ("3", 3, 2, "#45475a", "#cdd6f4"),
            ("=", 3, 3, "#a6e3a1", "#1e1e2e"),
            ("0", 4, 0, "#45475a", "#cdd6f4"),
            (".", 4, 1, "#45475a", "#cdd6f4"),
        ]

        for (text, row, col, bg, fg) in buttons:
            colspan = 2 if text == "0" else 1
            btn = tk.Button(
                buttons_frame,
                text=text,
                font=("Segoe UI", 16, "bold"),
                bg=bg,
                fg=fg,
                activebackground="#585b70",
                activeforeground="#ffffff",
                bd=0,
                relief="flat",
                cursor="hand2",
                command=lambda t=text: self.on_button_click(t),
            )
            btn.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4, sticky="nsew")

        for i in range(5):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

        footer = tk.Label(
            self.root,
            text="© 2027 SEJ | Simple Calculator v1.0",
            font=("Segoe UI", 9),
            bg="#1e1e2e",
            fg="#6c7086",
        )
        footer.pack(pady=(6, 10))

        self.root.bind("<Key>", self.on_key_press)
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<BackSpace>", lambda e: self.backspace())
        self.root.bind("<Escape>", lambda e: self.clear())

    def on_button_click(self, char):
        if char == "C":
            self.clear()
        elif char == "⌫":
            self.backspace()
        elif char == "=":
            self.calculate()
        else:
            self.append_char(char)

    def append_char(self, char):
        if self.expression == "Error":
            self.expression = ""

        display_char = char
        if char in "0123456789.+-×÷":
            if char == ".":
                if not self._can_add_decimal():
                    return
            if char in "+-×÷":
                if not self.expression and char != "-":
                    return
                if self.expression and self.expression[-1] in "+-×÷":
                    self.expression = self.expression[:-1] + char
                    self._update_display()
                    return
            self.expression += display_char
            self._update_display()

    def _can_add_decimal(self):
        if not self.expression:
            return True
        current_number = self._current_number()
        return "." not in current_number

    def _current_number(self):
        number = []
        for ch in reversed(self.expression):
            if ch in "+-×÷":
                break
            number.append(ch)
        return "".join(reversed(number))

    def clear(self):
        self.expression = ""
        self.display_var.set("0")

    def backspace(self):
        if self.expression == "Error":
            self.clear()
            return
        self.expression = self.expression[:-1]
        self._update_display()

    def _update_display(self):
        self.display_var.set(self.expression if self.expression else "0")

    def calculate(self):
        if not self.expression or self.expression == "Error":
            return

        expr = self.expression
        if expr[-1] in "+-×÷.":
            expr = expr[:-1]
        if not expr:
            return

        try:
            result = self._evaluate_expression(expr)
            if result is None:
                self.expression = "Error"
                self.display_var.set("Error")
                return
            formatted = self._format_result(result)
            self.expression = formatted
            self.display_var.set(formatted)
        except ZeroDivisionError:
            self.expression = "Error"
            self.display_var.set("Cannot divide by 0")
            self.root.after(1500, self._reset_error_display)
        except Exception:
            self.expression = "Error"
            self.display_var.set("Error")
            self.root.after(1500, self._reset_error_display)

    def _reset_error_display(self):
        if self.display_var.get() in ("Error", "Cannot divide by 0"):
            self.clear()

    def _evaluate_expression(self, expr):
        tokens = self._tokenize(expr)
        if not tokens:
            return None

        # First pass: handle multiplication and division
        output = []
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token in ("×", "÷"):
                if not output:
                    raise ValueError("Invalid expression")
                left = output.pop()
                i += 1
                if i >= len(tokens):
                    raise ValueError("Invalid expression")
                right = tokens[i]
                if not isinstance(left, (int, float)) or not isinstance(right, (int, float)):
                    raise ValueError("Invalid expression")
                if token == "×":
                    output.append(left * right)
                else:
                    if right == 0:
                        raise ZeroDivisionError("Division by zero")
                    output.append(left / right)
            else:
                output.append(token)
            i += 1

        # Second pass: handle addition and subtraction
        if not output:
            return None
        result = output[0]
        if not isinstance(result, (int, float)):
            raise ValueError("Invalid expression")
        i = 1
        while i < len(output):
            op = output[i]
            i += 1
            if i >= len(output):
                raise ValueError("Invalid expression")
            right = output[i]
            if not isinstance(right, (int, float)):
                raise ValueError("Invalid expression")
            if op == "+":
                result = result + right
            elif op == "-":
                result = result - right
            else:
                raise ValueError("Invalid operator")
            i += 1

        return result

    def _tokenize(self, expr):
        tokens = []
        num = ""
        i = 0
        while i < len(expr):
            ch = expr[i]
            if ch.isdigit() or ch == ".":
                num += ch
            elif ch in "+-×÷":
                # Handle unary minus
                if ch == "-" and (i == 0 or expr[i - 1] in "+-×÷"):
                    num += ch
                else:
                    if num == "" or num == "-":
                        raise ValueError("Invalid expression")
                    tokens.append(self._to_number(num))
                    tokens.append(ch)
                    num = ""
            else:
                raise ValueError("Invalid character")
            i += 1

        if num != "":
            if num == "-":
                raise ValueError("Invalid expression")
            tokens.append(self._to_number(num))
        return tokens

    def _to_number(self, value):
        if value.count(".") > 1:
            raise ValueError("Invalid number")
        if "." in value:
            return float(value)
        return int(value)

    def _format_result(self, result):
        if isinstance(result, float):
            if result.is_integer():
                return str(int(result))
            # Limit floating point noise
            formatted = f"{result:.10f}".rstrip("0").rstrip(".")
            return formatted
        return str(result)

    def on_key_press(self, event):
        char = event.char
        if char in "0123456789.+-*/":
            mapped = {"*": "×", "/": "÷"}.get(char, char)
            self.append_char(mapped)
        elif char.lower() == "c":
            self.clear()


def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
