import customtkinter as ctk
from tracker import (
    load_filaments,
    save_filaments,
    add_filament,
    remove_filament,
    edit_filament,
    use_filament
)
from tkinter import messagebox

filaments = load_filaments()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
app = ctk.CTk()
app.title("Filament Tracker")
app.geometry("1000x650")
app.resizable(False, False)

frame = ctk.CTkFrame(
    app, 
    width=800,
    height=200,
    fg_color="#335480",
    corner_radius=10
)
title = ctk.CTkLabel(
    frame,
    text="Filament Tracker",
    font=ctk.CTkFont(size=30, weight="bold"),
    text_color="white"
)
add_button = ctk.CTkButton(
    frame,
    text="Add Filament",
    width=150,
    height=40,
    fg_color="#1E3169",
    hover_color="#0E1733",
    corner_radius=10,
) 
inventory = ctk.CTkScrollableFrame(
    app,
    fg_color="#335480",
    corner_radius=10,
)

def refresh_inventory():
    for widget in inventory.winfo_children():
        widget.destroy()

    for index, filament in enumerate(filaments):
        filament_frame = ctk.CTkFrame(
            inventory,
            width=2000,
            height=100,
            fg_color="#1E3169",
            corner_radius=10
        )
        filament_frame.pack(fill="x", padx=20, pady=10)

        filament_label = ctk.CTkLabel(
            filament_frame,
            text=f"{filament['brand']}  {filament['color']}  {filament['material']}  {filament['weight']}g",
            font=ctk.CTkFont(size=20),
            text_color="white"
        )
        filament_label.pack(side="left", padx=20)

        edit_button = ctk.CTkButton(
            filament_frame,
            text="Edit",
            width=100,
            height=40,
            fg_color="#3454B4",
            hover_color="#28418C",
            corner_radius=10,
            
        )
        edit_button.configure(command=lambda i=index: open_edit_window(i))
        edit_button.pack(side="right", padx=20, pady=20)

        remove_button = ctk.CTkButton(
            filament_frame,
            text="Remove",
            width=100,
            height=40,
            fg_color="#C0392B",
            hover_color="#922B21",
            corner_radius=10,
        )
        remove_button.configure(command=lambda i=index: handle_remove(i))
        remove_button.pack(side="right", padx=20)

        use_button = ctk.CTkButton(
            filament_frame,
            text="Use",
            width=100,
            height=40,
            fg_color="#27AE60",
            hover_color="#1E8449",
            corner_radius=10,
        )
        use_button.configure(command=lambda i=index: open_use_window(i))
        use_button.pack(side="right", padx=20)

def open_add_window():
    window = ctk.CTkToplevel(app)
    window.title("Add Filament")
    window.geometry("400x500")
    window.resizable(False, False)
    window.grab_set()


    brand_input = ctk.CTkOptionMenu(
        window,
        values=["None","Bambu Lab", "SUNLU", "eSUN", "Polymaker", "Creality", "ELEGOO", "Prusament",
                 "Overture", "JAYO", "Anycubic", "Hatchbox", "ERYONE", "GEEETECH", "AMOLEN",
                   "Flashforge", "Duramic 3D", "Kingroon", "Fiberlogy", "Hatchbox", "MatterHackers",
                     "Inland", "3D Fuel", "Voxelab", "Ziro", "Numakers", "PolyTerra", "SainSmart",
                       "3D Printing Canada", "Other",],
        width=300,
        height=40,
        corner_radius=10,
    )
    brand_input.pack(pady=10)

    color_input = ctk.CTkEntry(
        window,
        placeholder_text="Color",
        width=300,
        height=40,
        corner_radius=10,
    )
    color_input.pack(pady=10)

    material_input = ctk.CTkOptionMenu(
        window,
        values=["None","PLA", "PLA+", "PLA Pro", "PLA Basic", "PLA Matte", "PLA Silk", "PLA Wood", "PLA Glow",
                 "PLA-CF", "PLA High Speed", "PETG", "PETG-CF", "PETG High Flow", "PET", "PET-CF", "ABS",
                   "ABS+", "ABS-GF", "ASA", "ASA-CF", "TPU", "TPU 95A", "TPU 85A", "TPE", "PC", "PC-CF", 
                   "PA", "PA6", "PA12", "PA6-CF", "PA6-GF", "PA12-CF", "PPA-CF", "PPS-CF", "PVA", "HIPS",
                     "PP", "PCTG", "PEEK", "PEI", "Other",],
        width=300,
        height=40,
        corner_radius=10,
    )
    material_input.pack(pady=10)


    weight_input = ctk.CTkEntry(
        window,
        placeholder_text="Weight (g)",
        width=300,
        height=40,
        corner_radius=10,
    )
    weight_input.insert(0, "1000")
    weight_input.pack(pady=10)

    quantity = ctk.IntVar(value=1)

    quantity_label = ctk.CTkLabel(window, text="Quantity")
    quantity_label.pack(pady=5)

    quantity_frame = ctk.CTkFrame(window, fg_color="transparent")
    quantity_frame.pack(pady=10)

    def increase_quantity():
        quantity.set(quantity.get() + 1)

    def decrease_quantity():
        if quantity.get() > 1:
            quantity.set(quantity.get() - 1)

    minus_button = ctk.CTkButton(
        quantity_frame,
        text="-",
        width=40,
        height=40,
        fg_color="#1E3169",
        hover_color="#0E1733",
        command=decrease_quantity
    )
    minus_button.pack(side="left", padx=10)

    quantity_display = ctk.CTkLabel(
        quantity_frame,
        textvariable=quantity,
        width=50,
        font=ctk.CTkFont(size=20, weight="bold")
    )
    quantity_display.pack(side="left", padx=10)

    plus_button = ctk.CTkButton(
        quantity_frame,
        text="+",
        width=40,
        height=40,
        fg_color="#1E3169",
        hover_color="#0E1733",
        command=increase_quantity
    )
    plus_button.pack(side="left", padx=10)

    def handle_add():
        brand = brand_input.get()
        color = color_input.get()
        material = material_input.get()
        weight = weight_input.get()

        if not color or not weight:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
        if brand == "None" or material == "None":
            messagebox.showerror("Error", "Please select a brand and material.")
            return

        try:
            weight = float(weight)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight.")
            return

        for _ in range(quantity.get()):
            add_filament(filaments, brand, color, material, float(weight))
        save_filaments(filaments)
        refresh_inventory()
        window.destroy()


    save_button = ctk.CTkButton(
        window,
        text="Save",
        width=100,
        height=40,
        fg_color="#1E3169",
        hover_color="#0E1733",
        corner_radius=10,
        command=handle_add
    )

    save_button.pack()

def handle_remove(index):
    confirmation = messagebox.askyesno("Confirm Removal", "Are you sure you want to remove this filament?")
    if confirmation:
        remove_filament(filaments, index)
        save_filaments(filaments)
        refresh_inventory()

def open_edit_window(index):
    filament = filaments[index]
    window = ctk.CTkToplevel(app)
    window.title("Edit Filament")
    window.geometry("400x310")
    window.resizable(False, False)
    window.grab_set()

    brand_input = ctk.CTkOptionMenu(
        window,
        values=["None","Bambu Lab", "SUNLU", "eSUN", "Polymaker", "Creality", "ELEGOO", "Prusament",
                 "Overture", "JAYO", "Anycubic", "Hatchbox", "ERYONE", "GEEETECH", "AMOLEN",
                   "Flashforge", "Duramic 3D", "Kingroon", "Fiberlogy", "Hatchbox", "MatterHackers",
                     "Inland", "3D Fuel", "Voxelab", "Ziro", "Numakers", "PolyTerra", "SainSmart",
                       "3D Printing Canada", "Other",],
        width=300,
        height=40,
        corner_radius=10,
    )
    brand_input.pack(pady=10)
    brand_input.set(filament['brand'])

    color_input = ctk.CTkEntry(
        window,
        placeholder_text="Color",
        width=300,
        height=40,
        corner_radius=10,
    )
    color_input.pack(pady=10)
    color_input.insert(0, filament['color'])

    material_input = ctk.CTkOptionMenu(
        window,
        values=["None","PLA", "PLA+", "PLA Pro", "PLA Basic", "PLA Matte", "PLA Silk", "PLA Wood", "PLA Glow",
                 "PLA-CF", "PLA High Speed", "PETG", "PETG-CF", "PETG High Flow", "PET", "PET-CF", "ABS",
                   "ABS+", "ABS-GF", "ASA", "ASA-CF", "TPU", "TPU 95A", "TPU 85A", "TPE", "PC", "PC-CF", 
                   "PA", "PA6", "PA12", "PA6-CF", "PA6-GF", "PA12-CF", "PPA-CF", "PPS-CF", "PVA", "HIPS",
                     "PP", "PCTG", "PEEK", "PEI", "Other",],
        width=300,
        height=40,
        corner_radius=10,
    )
    material_input.pack(pady=10)
    material_input.set(filament['material'])

    weight_input = ctk.CTkEntry(
        window,
        placeholder_text="Weight (g)",
        width=300,
        height=40,
        corner_radius=10,
    )
    weight_input.pack(pady=10)
    weight_input.insert(0, str(filament['weight']))

    def handle_edit():
        brand = brand_input.get()
        color = color_input.get()
        material = material_input.get()
        weight = weight_input.get()

        if not color or not weight:
            messagebox.showerror("Error",("Please fill in all fields."))
            return
        if brand ==("None") or material ==("None"):
            messagebox.showerror("Error",("Please select a brand and material."))
            return

        try:
            weight = float(weight)
        except ValueError:
            messagebox.showerror("Error",("Please enter a valid weight."))
            return

        edit_filament(filaments, index, brand, color, material, float(weight))
        save_filaments(filaments)
        refresh_inventory()
        window.destroy()


    save_button = ctk.CTkButton(
        window,
        text="Save",
        width=100,
        height=40,
        fg_color="#1E3169",
        hover_color="#0E1733",
        corner_radius=10,
        command=handle_edit
    )

    save_button.pack(pady=10)

def open_use_window(index):
    filament = filaments[index]
    window = ctk.CTkToplevel(app)
    window.title("Use Filament")
    window.geometry("400x125")
    window.resizable(False, False)
    window.grab_set()

    weight_input = ctk.CTkEntry(
        window,
        placeholder_text="Enter used weight (g)",
        width=300,
        height=40,
        corner_radius=10,
    )
    weight_input.pack(pady=10)

    def handle_use():
        weight_to_use = weight_input.get()

        if not weight_to_use:
            messagebox.showerror("Error", "Please fill in the weight to use.")
            return

        try:
            weight_to_use = float(weight_to_use)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight.")
            return

        if weight_to_use > filament['weight']:
            messagebox.showerror("Error", "Not enough filament available.")
            return

        use_filament(filaments, index, float(weight_to_use))
        save_filaments(filaments)
        refresh_inventory()
        window.destroy()

    use_button = ctk.CTkButton(
        window,
        text="Use",
        width=100,
        height=50,
        fg_color="#1E3169",
        hover_color="#0E1733",
        corner_radius=10,
        command=handle_use
    )

    use_button.pack()

frame.pack(
    fill="both",
    padx=20,
    pady=20
)

title.pack(side="left", pady=20, padx=20)

add_button.pack(side="right", pady=20, padx=20)

inventory.pack(fill="both", expand=True, padx=20, pady=20)

add_button.configure(command=open_add_window)

refresh_inventory()

app.mainloop()