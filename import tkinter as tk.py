import tkinter as tk


def greet_user():
    name = name_entry.get()

    if name.strip():
        result_label.config(text=f"Hello, {name}!")
    else:
        result_label.config(text="Please enter your name.")


window = tk.Tk()
window.title("Name Greeter")
window.geometry("350x200")

instruction_label = tk.Label(
    window,
    text="Enter your name:",
    font=("Arial", 12)
)
instruction_label.pack(pady=10)

name_entry = tk.Entry(
    window,
    width=25,
    font=("Arial", 12)
)
name_entry.pack(pady=5)

greet_button = tk.Button(
    window,
    text="Greet Me",
    command=greet_user
)
greet_button.pack(pady=10)

result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14)
)
result_label.pack(pady=10)

window.mainloop()