import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())

        # Simple Interest
        simple_interest = (principal * time * rate) / 100

        # Compound Interest (compounded annually)
        compound_interest = principal * ((1 + rate/100)**time - 1)

        label_result_si.config(text=f"Simple Interest: {simple_interest:.2f}")
        label_result_ci.config(text=f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x300")
root.config(bg="lightblue")

tk.Label(root, text="Principal Amount:", bg="lightblue").pack(pady=5)
entry_principal = tk.Entry(root)
entry_principal.pack()

tk.Label(root, text="Time Period (years):", bg="lightblue").pack(pady=5)
entry_time = tk.Entry(root)
entry_time.pack()

tk.Label(root, text="Rate of Interest (%):", bg="lightblue").pack(pady=5)
entry_rate = tk.Entry(root)
entry_rate.pack()

# button
btn_calculate = tk.Button(root, text="Calculate", command=calculate_interest, bg="green", fg="white")
btn_calculate.pack(pady=15)

label_result_si = tk.Label(root, text="Simple Interest: ", bg="lightblue", font=("Arial", 12))
label_result_si.pack()

label_result_ci = tk.Label(root, text="Compound Interest: ", bg="lightblue", font=("Arial", 12))
label_result_ci.pack()

root.mainloop()