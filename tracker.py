import json
import os


def view_inventory(filaments):
    if not filaments:
        print("There are no filaments in the inventory.")
    else:
        print("\n--- Filament Inventory ---")
        for i, filament in enumerate(filaments, start=1):
            print(f"\nSpool #{i}")
            for key, value in filament.items():
                print(f"{key.capitalize()}: {value}")

def add_filament(filaments):
    brand = input("Brand:")
    color = input("Color:")
    material = input("Material:")
    weight = float(input("Weight:"))

    filament = {
        'brand': brand,
        "color": color,
        "material": material,
        "weight": weight
    }
    filaments.append(filament)

def remove_filament(filaments):
    print("\n--- Filament Inventory ---")
    for i, filament in enumerate(filaments, start=1):
        print(f"\nSpool #{i}")
        for key, value in filament.items():
            print(f"{key.capitalize()}: {value}")

    try:
        spool_number = int(input("Enter the spool number to remove: "))
        if 1 <= spool_number <= len(filaments):
            removed_filament = filaments.pop(spool_number - 1)
            print(f"Removed filament: {removed_filament['brand']} - {removed_filament['color']}")
        else:
            print("Invalid spool number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def choice():
    
    while True:
        print("\n1. Add filament")
        print("2. Remove filament")
        print("3. View inventory")
        print("4. Exit")

        try:
            user_input = int(input("Enter your choice 1 2 3 or 4: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if user_input == 1:
        
            adding_filament = int(input("How many spools of filament would you like to add? "))

            for i in range(adding_filament):
                    add_filament(filaments)

        elif user_input == 3:
            if not filaments: 
                print("There are no filaments in the inventory.")
            else:
                view_inventory(filaments)
        elif user_input == 2:
            if not filaments:
                print("There arent any filaments to remove.")
            else:
                remove_filament(filaments)
                
                            
        elif user_input == 4:
            break



if os.path.exists("filaments.json"):
    with open("filaments.json", "r") as file:
        filaments = json.load(file)
else:
    filaments = []

choice()


with open("filaments.json", "w") as file:
    json.dump(filaments, file, indent=4)
