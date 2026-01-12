#!/usr/bin/env python3
"""Simple Calculator App with Orange and Black GUI"""

import tkinter as tk
from tkinter import messagebox


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.configure(bg="#1a1a1a")
        self.root.resizable(False, False)

        # Current expression and display value
        self.expression = ""
        self.current_input = "0"
        self.result_displayed = False

        # Colors
        self.bg_color = "#1a1a1a"
        self.display_bg = "#2d2d2d"
        self.btn_num_bg = "#3d3d3d"
        self.btn_op_bg = "#ff8c00"
        self.btn_text = "#ffffff"
        self.btn_op_text = "#ffffff"

        self.create_display()
        self.create_buttons()

    def create_display(self):
        """Create the calculator display"""
        self.display_frame = tk.Frame(self.root, bg=self.bg_color)
        self.display_frame.pack(padx=10, pady=10)

        self.display = tk.Entry(
            self.display_frame,
            font=("Arial", 32, "bold"),
            bg=self.display_bg,
            fg=self.btn_op_bg,
            justify="right",
            bd=0,
            insertbackground=self.btn_op_bg,
            width=15
        )
        self.display.pack(ipady=15, ipadx=10)
        self.display.insert(0, "0")
        self.display.configure(state="readonly")

    def create_buttons(self):
        """Create calculator buttons"""
        btn_frame = tk.Frame(self.root, bg=self.bg_color)
        btn_frame.pack(padx=10, pady=(0, 10))

        # Button layout
        buttons = [
            ["C", "\u00b1", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="]
        ]

        for row_idx, row in enumerate(buttons):
            for col_idx, btn_text in enumerate(row):
                # Determine button properties
                if btn_text in ["/", "*", "-", "+", "="]:
                    bg_color = self.btn_op_bg
                    fg_color = self.btn_op_text
                elif btn_text in ["C", "\u00b1", "%"]:
                    bg_color = "#4d4d4d"
                    fg_color = self.btn_text
                else:
                    bg_color = self.btn_num_bg
                    fg_color = self.btn_text

                # Special handling for "0" button (spans 2 columns)
                if btn_text == "0":
                    btn = tk.Button(
                        btn_frame,
                        text=btn_text,
                        font=("Arial", 20, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        activebackground=self.lighten_color(bg_color),
                        activeforeground=fg_color,
                        bd=0,
                        width=7,
                        height=2,
                        command=lambda t=btn_text: self.on_button_click(t)
                    )
                    btn.grid(row=row_idx, column=col_idx, columnspan=2, padx=2, pady=2, sticky="w")
                elif row_idx == 4 and col_idx > 0:
                    # Adjust column for buttons after "0"
                    btn = tk.Button(
                        btn_frame,
                        text=btn_text,
                        font=("Arial", 20, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        activebackground=self.lighten_color(bg_color),
                        activeforeground=fg_color,
                        bd=0,
                        width=3,
                        height=2,
                        command=lambda t=btn_text: self.on_button_click(t)
                    )
                    btn.grid(row=row_idx, column=col_idx + 1, padx=2, pady=2)
                else:
                    btn = tk.Button(
                        btn_frame,
                        text=btn_text,
                        font=("Arial", 20, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        activebackground=self.lighten_color(bg_color),
                        activeforeground=fg_color,
                        bd=0,
                        width=3,
                        height=2,
                        command=lambda t=btn_text: self.on_button_click(t)
                    )
                    btn.grid(row=row_idx, column=col_idx, padx=2, pady=2)

    def lighten_color(self, color):
        """Lighten a hex color for hover effect"""
        if color == self.btn_op_bg:
            return "#ffaa33"
        return "#5d5d5d"

    def update_display(self, value):
        """Update the display with a new value"""
        self.display.configure(state="normal")
        self.display.delete(0, tk.END)
        self.display.insert(0, value)
        self.display.configure(state="readonly")

    def on_button_click(self, btn_text):
        """Handle button clicks"""
        if btn_text == "C":
            self.clear()
        elif btn_text == "\u00b1":
            self.toggle_sign()
        elif btn_text == "%":
            self.percentage()
        elif btn_text in ["+", "-", "*", "/"]:
            self.add_operator(btn_text)
        elif btn_text == "=":
            self.calculate()
        elif btn_text == ".":
            self.add_decimal()
        else:
            self.add_digit(btn_text)

    def clear(self):
        """Clear the calculator"""
        self.expression = ""
        self.current_input = "0"
        self.result_displayed = False
        self.update_display("0")

    def toggle_sign(self):
        """Toggle the sign of current number"""
        if self.current_input and self.current_input != "0":
            if self.current_input.startswith("-"):
                self.current_input = self.current_input[1:]
            else:
                self.current_input = "-" + self.current_input
            self.update_display(self.current_input)

    def percentage(self):
        """Convert current number to percentage"""
        if self.current_input:
            try:
                value = float(self.current_input) / 100
                self.current_input = self.format_result(value)
                self.update_display(self.current_input)
            except ValueError:
                pass

    def add_operator(self, op):
        """Add an operator to the expression"""
        if self.current_input:
            self.expression += self.current_input + op
            self.current_input = ""
            self.result_displayed = False

    def add_decimal(self):
        """Add a decimal point"""
        if self.result_displayed:
            self.current_input = "0."
            self.result_displayed = False
        elif "." not in self.current_input:
            if not self.current_input:
                self.current_input = "0."
            else:
                self.current_input += "."
        self.update_display(self.current_input if self.current_input else "0")

    def add_digit(self, digit):
        """Add a digit to the current input"""
        if self.result_displayed:
            self.current_input = digit
            self.result_displayed = False
        else:
            # Check digit limit (5 digits, not counting decimal point or negative sign)
            digits_only = self.current_input.replace(".", "").replace("-", "")
            if len(digits_only) >= 5:
                return

            if self.current_input == "0":
                self.current_input = digit
            else:
                self.current_input += digit

        self.update_display(self.current_input)

    def calculate(self):
        """Calculate the result"""
        if not self.expression and not self.current_input:
            return

        full_expression = self.expression + self.current_input

        if not full_expression:
            return

        try:
            # Evaluate the expression safely
            result = eval(full_expression)
            formatted_result = self.format_result(result)

            self.update_display(formatted_result)
            self.expression = ""
            self.current_input = formatted_result
            self.result_displayed = True

        except ZeroDivisionError:
            self.update_display("Error")
            self.expression = ""
            self.current_input = ""
            self.result_displayed = True
        except Exception:
            self.update_display("Error")
            self.expression = ""
            self.current_input = ""
            self.result_displayed = True

    def format_result(self, value):
        """Format result with up to 4 decimal places and 5 digit limit"""
        # Round to 4 decimal places
        rounded = round(value, 4)

        # Check if it's effectively an integer
        if rounded == int(rounded):
            result = str(int(rounded))
        else:
            result = str(rounded)
            # Remove trailing zeros after decimal
            if "." in result:
                result = result.rstrip("0").rstrip(".")

        # Handle numbers larger than 5 digits
        if "." in result:
            integer_part, decimal_part = result.split(".")
        else:
            integer_part = result
            decimal_part = ""

        # Limit integer part to 5 digits (excluding negative sign)
        int_digits = integer_part.lstrip("-")
        if len(int_digits) > 5:
            # Use scientific notation for large numbers
            return f"{value:.2e}"

        return result


def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
