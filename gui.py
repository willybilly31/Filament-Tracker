import customtkinter as ctk
import tracker

filaments = tracker.load_filaments()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Filament Tracker")
app.geometry("1000x650")

title = ctk.CTkLabel(
    app, 
    text="Filament Tracker", 
    font=ctk.CTkFont(size=30, weight="bold"))
title.pack(pady=20)

def handle_add_filament():
    tracker.add_filament(filaments)
    tracker.save_filaments

button = ctk.CTkButton(
    app,
    text="+ Add Filament",
    command=handle_add_filament
)
button.pack(pady=10)

app.mainloop()
