import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Python Calculator")
root.geometry("400x600")
root.config(bg="#FFDDEE")  # light pink background

expression = ""

# Function to update display
def update_display(value):
    global expression
    expression += str(value)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set(expression)

def calculate_operator(op):
    global expression
    try:
        # Evaluate the expression entered
        if op == "%":
            # Modulus operation: only integers
            parts = expression.split("%")
            if len(parts) == 2:
                n1 = int(parts[0])
                n2 = int(parts[1])
                result = n1 % n2
            else:
                raise ValueError
        elif op == "AVG":
            # Average: format "sum/ count"
            parts = expression.split("/")
            if len(parts) == 2:
                total_sum = float(parts[0])
                count = float(parts[1])
                if count != 0:
                    result = total_sum / count
                else:
                    messagebox.showinfo("Error", "Count cannot be zero!")
                    return
            else:
                raise ValueError
        elif op == "%P":
            # Percentage: format "num/total"
            parts = expression.split("/")
            if len(parts) == 2:
                num = float(parts[0])
                total = float(parts[1])
                if total != 0:
                    result = (num / total) * 100
                else:
                    messagebox.showinfo("Error", "Total cannot be zero!")
                    return
            else:
                raise ValueError
        else:
            # Standard arithmetic
            result = eval(expression)
        input_text.set(str(result))
        expression = str(result)
    except:
        messagebox.showerror("Error", "Invalid Expression!")
        expression = ""
        input_text.set(expression)

# Display
input_text = tk.StringVar()
screen = tk.Entry(root, textvariable=input_text, font=("Arial", 24), bd=10, justify="right")
screen.pack(fill="both", ipady=15, padx=10, pady=10)

# Buttons layout
frame = tk.Frame(root, bg="#FFDDEE")
frame.pack()

button_texts = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C", "%", "AVG", "%P"]
]

for r, row in enumerate(button_texts):
    for c, char in enumerate(row):
        if char == "C":
            tk.Button(frame, text=char, width=10, height=3, bg="white", fg="black",
                      command=clear).grid(row=r, column=c, padx=5, pady=5)
        elif char == "=":
            tk.Button(frame, text=char, width=10, height=3, bg="white", fg="black",
                      command=lambda: calculate_operator(None)).grid(row=r, column=c, padx=5, pady=5)
        elif char in ["%", "AVG", "%P"]:
            tk.Button(frame, text=char, width=10, height=3, bg="white", fg="black",
                      command=lambda x=char: calculate_operator(x)).grid(row=r, column=c, padx=5, pady=5)
        else:
            tk.Button(frame, text=char, width=10, height=3, bg="white", fg="black",
                      command=lambda x=char: update_display(x)).grid(row=r, column=c, padx=5, pady=5)

root.mainloop()
