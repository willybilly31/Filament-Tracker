import customtkinter as ctk

from tracker import (
    load_filaments,
    save_filaments,
    add_filament,
    remove_filament,
    edit_filament,
    use_filament
)

filaments = load_filaments()

app = ctk.CTk()
app.title("Filament Tracker")
app.geometry("1000x650")


def refresh_inventory():
    pass


def open_add_window():
    pass


def handle_add():
    pass


def handle_remove():
    pass


def open_edit_window():
    pass


def handle_edit():
    pass


def open_use_window():
    pass


def handle_use():
    pass


app.mainloop()