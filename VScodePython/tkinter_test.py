import tkinter as tk


def change_message():
    message_label.config(text="The button works!")


window = tk.Tk()
window.title("My First Tkinter Window")
window.geometry("400x250")

title_label = tk.Label(
    window,
    text="Hello from Tkinter",
    font=("Arial", 18)
)
title_label.pack(pady=30)

message_label = tk.Label(
    window,
    text="Click the button below.",
    font=("Arial", 12)
)
message_label.pack(pady=10)

button = tk.Button(
    window,
    text="Click Me",
    command=change_message
)
button.pack(pady=10)

quit_button = tk.Button(
    window,
    text="Close",
    command=window.destroy
)
quit_button.pack(pady=10)

window.mainloop()