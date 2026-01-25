import tkinter as tk

window = tk.Tk()
window.title("BMI Calculator")
window.minsize(400,300)
window.config(padx=20, pady=20)

tk.Label(text="Enter Your Weight (kg)").pack()
weight_entry = tk.Entry(window, width=20)
weight_entry.pack()

tk.Label(text="Enter Your Height (cm)").pack()
height_entry = tk.Entry(window, width=20)
height_entry.pack()

result_label = tk.Label(text="")
result_label.pack()

def calculate_bmi():
    weight = float(weight_entry.get())
    height_cm = float(height_entry.get())

    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        status = "Underweight"
    elif 18.5 <= bmi < 24.9:
        status = "Normal"
    elif 25 <= bmi < 29.9:
        status = "Overweight"
    else:
        status = "Obese"

    result_label.config(text=f"BMI: {bmi:.2f} ({status})")

my_button = tk.Button(text="Calculate BMI", command=calculate_bmi)
my_button.pack()

window.mainloop()
