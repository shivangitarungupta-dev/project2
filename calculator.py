#Import Tkinter Library
import tkinter as tk
import math
import matplotlib.pyplot as plt
import numpy as np
#Create main calculator window
root = tk.Tk()
root.title("CalcPro-All-in-one Calculator")
root.geometry("450x850")
root.configure(bg="gray15")
root.resizable(False,False)
#Create calculator heading
heading = tk.Label(root,
                   text="CalcPro",
                   font=("Arial", 20, "bold"),
                   bg="gray15",
                   fg="white")

heading.pack(pady=10)
subtitle = tk.Label(root,
                    text="All-in-One Calculator",
                    font=("Arial", 12),
                    bg="gray15",
                    fg="white")
subtitle.pack(pady=(0, 10))
#Create calculator display screen
display = tk.Entry(root, font=("Arial", 20,"bold"),
                   bg="white", fg="black",bd=0,
                   justify="right")

display.pack(padx=15, pady=10,ipady=8, fill="x")
#Function to handle button clicks
def press(key):
    text = display.get()

    try:
      #Clear the display 
        if key == "C":
            display.delete(0, tk.END)

        #Delete the last character
        elif key == "⌫":
            display.delete(0, tk.END)
            display.insert(0, text[:-1])
        elif key == "π":
            display.insert(tk.END, str(math.pi))

        elif key == "xʸ":
            display.insert(tk.END, "**")
        elif key == "Graph":
            from tkinter import simpledialog

            choice = simpledialog.askstring(
                "Graph Calculator",
                "Enter equation: x^2, x^3, sin(x), cos(x)"
            )

            if choice is None:
                return

            x = np.linspace(-10, 10, 400)

            if choice == "x^2":
                y = x ** 2

            elif choice == "x^3":
                y = x ** 3

            elif choice == "sin(x)":
                y = np.sin(x)

            elif choice == "cos(x)":
                y = np.cos(x)

            else:
                display.delete(0, tk.END)
                display.insert(0, "Invalid Equation")
                return

            plt.figure(figsize=(7, 5))
            plt.plot(x, y, color="blue", label=choice)
            plt.title("CalcPro Graph")
            plt.xlabel("X Axis")
            plt.ylabel("Y Axis")
            plt.grid(True)
            plt.legend()
            plt.show(block=False)
        #Perform mathematical operations
        elif key in ("=", "√", "x²", "1/x", "%", "±", "sin", "cos", "tan", "log", "ln"):
            expression = text.replace("×", "*").replace("÷", "/").replace("−", "-")

            #Validate the user input
            if any(c not in "0123456789.+-*/() " for c in expression):
                raise ValueError()
            #Evaluate the mathematical expression 
            result = eval(expression, {"__builtins__": {}}, {})
            #perform special calculations
            if key == "√":
                result = result ** 0.5
            elif key == "x²":
                result = result ** 2
            elif key == "1/x":
                result = 1 / result
            elif key == "%":
                result = result / 100
            elif key == "±":
                result = -result
            elif key == "sin":
                result = math.sin(math.radians(result))

            elif key == "cos":
                result = math.cos(math.radians(result))

            elif key == "tan":
                result = math.tan(math.radians(result))

            elif key == "log":
                result = math.log10(result)

            elif key == "ln":
                result = math.log(result)

            result = round(result, 10)

            display.delete(0, tk.END)
            display.insert(0, str(result))

            if key in ("sin", "cos", "tan", "log", "ln"):
                history.insert(0, f"{key}({text}) = {result}")
            else:
                history.insert(0, f"{text} = {result}")

        else:
            display.insert(tk.END, key)

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")
#Create a frame for calculator buttons
button_frame = tk.Frame(root, bg="gray15")
button_frame.pack(pady=5)
#Define calculator buttons
buttons = [
    "sin", "cos", "tan", "log",
    "ln", "π", "xʸ", "Graph",
    "C", "⌫", "%", "÷",
    "√", "x²", "1/x", "×",
    "7", "8", "9", "−",
    "4", "5", "6", "+",
    "1", "2", "3", "±",
    "00", "0", ".", "="
]
# Create buttons and assign colors
for i, button in enumerate(buttons):

    color = "darkslategray"

    if button == "C":
        color = "red"
    elif button == "=":
        color = "forestgreen"
    elif button in ["÷", "×", "−", "+", "±"]:
        color = "royal blue"
    elif button in ["⌫", "%", "√", "x²", "1/x"]:
        color = "slategray"
    # Arrange buttons in grid layout
    tk.Button(button_frame, text=button,
              font=("Arial", 18),
              width=4, height=1,
             bg=color, fg="white",
command=lambda b=button: press(b)).grid(row=i//4, column=i%4,
                     padx=3, pady=3)
# Create calculation history heading
history_label = tk.Label(root,
                         text="Calculation History",
                         font=("Arial", 12, "bold"),
                         bg=root.cget("bg"),
                         fg="white")

history_label.pack(pady=5)
# Display calculation history
history = tk.Listbox( root,
    height=2,
    font=("Arial", 12),
    bg="white",
    fg="black",
    bd=0,
    highlightthickness=0
)


history.pack(padx=15, pady=10, fill="x")
# Create clear history button
tk.Button(root,
          text="Clear History",
          font=("Arial", 12, "bold"),
          bg="red",
          fg="white",
          command=lambda: history.delete(0, tk.END)
          ).pack(pady=10)
# Keyboard input
def keyboard_input(event):
    if event.char and event.char in "0123456789.+-*/":
        press(event.char.replace("*", "×").replace("/", "÷"))
    elif event.keysym == "Return":
        press("=")
    elif event.keysym == "BackSpace":
        press("⌫")
    elif event.keysym == "Escape":
        press("C")
    return "break"

display.bind("<Key>", keyboard_input)
root.bind("<Key>", keyboard_input)
# BMI Calculator
def open_bmi():
    bmi_window = tk.Toplevel(root)
    bmi_window.title("BMI Calculator")
    bmi_window.geometry("350x400")
    bmi_window.configure(bg="darkslategray")

    tk.Label(bmi_window,
             text="BMI CALCULATOR",
             font=("Arial", 20, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(bmi_window,
             text="Enter Weight (kg)",
             bg="darkslategray",
             fg="white").pack()

    weight = tk.Entry(bmi_window, font=("Arial", 16))
    weight.pack(pady=10)

    tk.Label(bmi_window,
             text="Enter Height (cm)",
             bg="darkslategray",
             fg="white").pack()

    height = tk.Entry(bmi_window, font=("Arial", 16))
    height.pack(pady=10)

    def calculate_bmi():
        try:
            w = float(weight.get())
            h = float(height.get()) / 100

            if w <= 0 or h <= 0:
                raise ValueError

            bmi = w / (h ** 2)

            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal Weight"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obesity"

            result.config(
                text=f"BMI: {bmi:.2f}\n{category}")

        except ValueError:
            result.config(text="Invalid Input")

    tk.Button(bmi_window,
              text="Calculate BMI",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=calculate_bmi).pack(pady=10)

    result = tk.Label(bmi_window,
                      text="",
                      font=("Arial", 16, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    bmi_window.bind("<Return>", lambda event: calculate_bmi())
# Age Calculator
from datetime import date, datetime
import calendar

def open_age():
    age_window = tk.Toplevel(root)
    age_window.title("Age Calculator")
    age_window.geometry("350x350")
    age_window.configure(bg="darkslategray")

    tk.Label(age_window,
             text="AGE CALCULATOR",
             font=("Arial", 20, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(age_window,
             text="Enter DOB (DD/MM/YYYY)",
             bg="darkslategray",
             fg="white").pack(pady=5)

    dob = tk.Entry(age_window,
                   font=("Arial", 16))
    dob.pack(pady=10)

    def calculate_age():
        try:
            birth = datetime.strptime(
                dob.get(), "%d/%m/%Y").date()

            today = date.today()

            if birth > today:
                result.config(text="Invalid Date")
                return

            months = (today.year - birth.year) * 12
            months += today.month - birth.month

            def anniversary(n):
                y, m = divmod(
                    birth.year * 12 + birth.month - 1 + n, 12)
                m += 1
                d = min(birth.day,
                        calendar.monthrange(y, m)[1])
                return date(y, m, d)

            if anniversary(months) > today:
                months -= 1

            years, months_left = divmod(months, 12)
            days = (today - anniversary(months)).days

            result.config(
                text=f"{years} Years\n"
                     f"{months_left} Months\n"
                     f"{days} Days")

        except ValueError:
            result.config(text="Invalid Date Format")

    tk.Button(age_window,
              text="Calculate Age",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=calculate_age).pack(pady=10)

    result = tk.Label(age_window,
                      text="",
                      font=("Arial", 16, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    age_window.bind("<Return>", lambda event: calculate_age())

# EMI Calculator
def open_emi():
    emi_window = tk.Toplevel(root)
    emi_window.title("EMI Calculator")
    emi_window.geometry("380x450")
    emi_window.configure(bg="darkslategray")

    tk.Label(emi_window,
             text="EMI CALCULATOR",
             font=("Arial", 20, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(emi_window,
             text="Loan Amount (Rs.)",
             bg="darkslategray",
             fg="white").pack()

    amount = tk.Entry(emi_window,
                      font=("Arial", 14))
    amount.pack(pady=5)

    tk.Label(emi_window,
             text="Annual Interest Rate (%)",
             bg="darkslategray",
             fg="white").pack()

    rate = tk.Entry(emi_window,
                    font=("Arial", 14))
    rate.pack(pady=5)

    tk.Label(emi_window,
             text="Loan Duration (Years)",
             bg="darkslategray",
             fg="white").pack()

    years = tk.Entry(emi_window,
                     font=("Arial", 14))
    years.pack(pady=5)

    def calculate_emi():
        try:
            p = float(amount.get())
            r = float(rate.get()) / 1200
            n = int(years.get()) * 12

            if p <= 0 or r < 0 or n <= 0:
                raise ValueError

            if r == 0:
                emi = p / n
            else:
                emi = p*r*(1+r)**n / ((1+r)**n-1)

            total = emi * n
            interest = total - p

            result.config(
                text=f"Monthly EMI: Rs. {emi:.2f}\n"
                     f"Total Interest: Rs. {interest:.2f}\n"
                     f"Total Payment: Rs. {total:.2f}")

        except (ValueError, OverflowError, ZeroDivisionError):
            result.config(text="Invalid Input")

    tk.Button(emi_window,
              text="Calculate EMI",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=calculate_emi).pack(pady=15)

    result = tk.Label(emi_window,
                      text="",
                      font=("Arial", 12, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    emi_window.bind("<Return>", lambda event: calculate_emi())
# Advanced Tools Heading
tk.Label(root,
         text="ADVANCED TOOLS",
         font=("Arial", 14, "bold"),
         bg=root.cget("bg"),
         fg="white"
         ).pack(pady=5)
advanced_frame = tk.Frame(root, bg=root.cget("bg"))
advanced_frame.pack(pady=5)

tk.Button(advanced_frame,
          text="BMI Calculator",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_bmi).pack(side="left", padx=3)

tk.Button(advanced_frame,
          text="Age Calculator",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_age).pack(side="left", padx=3)

tk.Button(advanced_frame,
          text="EMI Calculator",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_emi).pack(side="left", padx=3)
# GST Calculator
def open_gst():
    gst_window = tk.Toplevel(root)
    gst_window.title("GST Calculator")
    gst_window.geometry("380x400")
    gst_window.configure(bg="darkslategray")

    tk.Label(gst_window,
             text="GST CALCULATOR",
             font=("Arial", 22, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(gst_window,
             text="Enter Amount (Rs.)",
             bg="darkslategray",
             fg="white").pack(pady=5)

    amount = tk.Entry(gst_window,
                      font=("Arial", 16))
    amount.pack(pady=5)

    tk.Label(gst_window,
             text="Enter GST Rate (%)",
             bg="darkslategray",
             fg="white").pack(pady=5)

    rate = tk.Entry(gst_window,
                    font=("Arial", 16))
    rate.pack(pady=5)

    def calculate_gst():
        try:
            a = float(amount.get())
            r = float(rate.get())

            if a < 0 or r < 0:
                raise ValueError

            gst = a * r / 100
            total = a + gst

            result.config(text=
                f"Original Amount: Rs. {a:.2f}\n"
                f"GST Amount: Rs. {gst:.2f}\n"
                f"Total Amount: Rs. {total:.2f}")

        except ValueError:
            result.config(text="Invalid Input!")

    tk.Button(gst_window,
              text="Calculate GST",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=calculate_gst).pack(pady=15)

    result = tk.Label(gst_window,
                      text="",
                      font=("Arial", 13, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    gst_window.bind("<Return>", lambda event: calculate_gst())

# Second Row of Advanced Buttons
advanced_frame2 = tk.Frame(root, bg=root.cget("bg"))
advanced_frame2.pack(pady=5)

tk.Button(advanced_frame2,
          text="GST Calculator",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_gst).pack(side="left", padx=3)
# Discount Calculator
def open_discount():
    discount_window = tk.Toplevel(root)
    discount_window.title("Discount Calculator")
    discount_window.geometry("380x400")
    discount_window.configure(bg="darkslategray")

    tk.Label(discount_window,
             text="DISCOUNT CALCULATOR",
             font=("Arial", 18, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(discount_window,
             text="Original Price (Rs.)",
             bg="darkslategray",
             fg="white").pack(pady=5)

    price = tk.Entry(discount_window,
                     font=("Arial", 16))
    price.pack(pady=5)

    tk.Label(discount_window,
             text="Discount Rate (%)",
             bg="darkslategray",
             fg="white").pack(pady=5)

    rate = tk.Entry(discount_window,
                    font=("Arial", 16))
    rate.pack(pady=5)

    def calculate_discount():
        try:
            p = float(price.get())
            r = float(rate.get())

            if p < 0 or r < 0 or r > 100:
                raise ValueError

            discount = p * r / 100
            final_price = p - discount

            result.config(text=
                f"Original Price: Rs. {p:.2f}\n"
                f"Discount: Rs. {discount:.2f}\n"
                f"Final Price: Rs. {final_price:.2f}")

        except ValueError:
            result.config(text="Invalid Input!")

    tk.Button(discount_window,
              text="Calculate Discount",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=calculate_discount).pack(pady=15)

    result = tk.Label(discount_window,
                      text="",
                      font=("Arial", 13, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    discount_window.bind("<Return>", lambda event: calculate_discount())

tk.Button(advanced_frame2,
          text="Discount Calculator",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_discount).pack(side="left", padx=3)
# Unit Converter
def open_unit():
    unit_window = tk.Toplevel(root)
    unit_window.title("Unit Converter")
    unit_window.geometry("380x400")
    unit_window.configure(bg="darkslategray")

    tk.Label(unit_window,
             text="UNIT CONVERTER",
             font=("Arial", 20, "bold"),
             bg="darkslategray",
             fg="white").pack(pady=15)

    tk.Label(unit_window,
             text="Enter Value",
             bg="darkslategray",
             fg="white").pack(pady=5)

    value = tk.Entry(unit_window,
                     font=("Arial", 16))
    value.pack(pady=5)

    tk.Label(unit_window,
             text="Select Conversion",
             bg="darkslategray",
             fg="white").pack(pady=10)

    options = [
        "Kilometer to Meter",
        "Meter to Kilometer",
        "Kilogram to Gram",
        "Gram to Kilogram",
        "Celsius to Fahrenheit",
        "Fahrenheit to Celsius",
        "Centimeter to Inch",
        "Inch to Centimeter"
    ]

    selected = tk.StringVar(unit_window)
    selected.set(options[0])

    tk.OptionMenu(unit_window,
                  selected,
                  *options).pack(pady=5)

    def convert():
        try:
            v = float(value.get())
            choice = selected.get()

            if choice == "Kilometer to Meter":
                answer = v * 1000
            elif choice == "Meter to Kilometer":
                answer = v / 1000
            elif choice == "Kilogram to Gram":
                answer = v * 1000
            elif choice == "Gram to Kilogram":
                answer = v / 1000
            elif choice == "Celsius to Fahrenheit":
                answer = (v * 9/5) + 32
            elif choice == "Fahrenheit to Celsius":
                answer = (v - 32) * 5/9
            elif choice == "Centimeter to Inch":
                answer = v / 2.54
            else:
                answer = v * 2.54

            result.config(text=f"Result: {answer:.2f}")

        except ValueError:
            result.config(text="Invalid Input!")

    tk.Button(unit_window,
              text="Convert",
              bg="royalblue",
              fg="white",
              font=("Arial", 12, "bold"),
              command=convert).pack(pady=15)

    result = tk.Label(unit_window,
                      text="",
                      font=("Arial", 16, "bold"),
                      bg="darkslategray",
                      fg="white")
    result.pack(pady=10)
    unit_window.bind("<Return>", lambda event: convert())

tk.Button(advanced_frame2,
          text="Unit Converter",
          bg="royalblue",
          fg="white",
          font=("Arial", 10, "bold"),
          command=open_unit).pack(side="left", padx=3)
# Set equal size for advanced buttons
for btn in advanced_frame.winfo_children():
    if isinstance(btn, tk.Button):
        btn.configure(width=15,
                      height=1,
                      font=("Arial", 10, "bold"))
        # Developer Information
tk.Label(root,
         text="Developed by Shivangi",
         font=("Arial", 10, "italic"),
         bg=root.cget("bg"),
         fg="lightgray"
         ).pack(pady=5) 
# Advanced Tools Button Style
def style_tools(frame):
    for btn in frame.winfo_children():
        if isinstance(btn, tk.Button):
            if btn.cget("text") in [
                "BMI Calculator",
                "Age Calculator",
                "EMI Calculator",
                "GST Calculator",
                "Discount Calculator",
                "Unit Converter"
            ]:
                btn.configure(
                    width=16,
                    height=1,
                    bg="royalblue",
                    fg="white",
                    font=("Arial", 10, "bold")
                )
        elif isinstance(btn, tk.Frame):
            style_tools(btn)

style_tools(root)
# Equal size and spacing for calculator buttons
def equal_buttons(frame):
    for btn in frame.winfo_children():
        if isinstance(btn, tk.Button):
            if btn.winfo_manager() == "grid":
                btn.configure(
                    width=5,
                    height=1,
                    font=("Arial", 14, "bold"),
                    bg="royalblue",
fg="white",
activebackground="dodgerblue",
activeforeground="white",
                    bd=0,
                    relief="flat"
                )
                btn.grid_configure(
                    padx=3,
                    pady=3,
                    sticky="nsew"
                )
        elif isinstance(btn, tk.Frame):
            equal_buttons(btn)

equal_buttons(root)
display.configure(
    font=("Arial", 24, "bold"),
    bd=0,
    highlightthickness=0
)

display.pack_configure(
    padx=70, pady=10, fill="x"
)

history.configure(
    height=1,
    font=("Arial", 24),
    bd=0,
    highlightthickness=0
)

history.pack_configure(
    padx=70, pady=10, fill="x"
)
history.pack_configure(ipady=8)
# Run the calculator application
root.mainloop()