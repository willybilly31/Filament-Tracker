import json
import os


def save_filaments(filaments):
    with open("filaments.json", "w") as file:
        json.dump(filaments, file, indent=4)

def view_inventory(filaments):
    if not filaments:
        print("There are no filaments in the inventory.")
    else:
        print("\n--- Filament Inventory ---")
        for i, filament in enumerate(filaments, start=1):
            print(f"\nSpool #{i}")
            for key, value in filament.items():
                print(f"{key.capitalize()}: {value}")

def add_filament(filament, brand, color, material, weight):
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
        print("3. Edit filament")
        print("4. View inventory")
        print("5. Exit")

        try:
            user_input = int(input("Enter your choice 1 2 3 4 or 5: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if user_input == 1: #Add filament
        
            adding_filament = int(input("How many spools of filament would you like to add? "))

            for i in range(adding_filament):
                    add_filament(filaments)

        elif user_input == 2: #Remove filament
            if not filaments:
                print("There arent any filaments to remove.")
            else:
                remove_filament(filaments)

        elif user_input == 3: #Edit filament
            if not filaments: 
                print("There are no filaments in the inventory.")
            else:
                edit_filament(filaments)        
                            
        elif user_input == 4: #View inventory
            if not filaments:
                print("There are no filaments in the inventory.")
            else:
                view_inventory(filaments)
            
        elif user_input == 5: #Exit
            break

def edit_filament(filaments):
    print("\n--- Filament Inventory ---")
    for i, filament in enumerate(filaments, start=1):
        print(f"\nSpool #{i}")
        for key, value in filament.items():
            print(f"{key.capitalize()}: {value}")

    try:
        spool_number = int(input("Enter the number of the spool you want to edit:"))
        if 1 <= spool_number <= len(filaments):
            filament = filaments[spool_number - 1]
            print("\nEnter new values (leave blank to leave unchanged):")
            brand = input(f"Brand ({filament['brand']}): ")
            color = input(f"Color ({filament['color']}): ")
            material = input(f"Material ({filament['material']}): ")
            weight_input = input(f"Weight ({filament['weight']}): ")
            if brand:
                filament['brand'] = brand
            if color:
                filament['color'] = color
            if material:        
                filament['material'] = material
            if weight_input:
                try:
                    filament['weight'] = float(weight_input)
                except ValueError:
                    print("Invalid weight input. Weight not changed.")
        else:
            print("Invalid spool number.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def load_filaments():
    if os.path.exists("filaments.json"):
        with open("filaments.json", "r") as file:
            return json.load(file)
    return []


if __name__ == "__main__":
    filaments = load_filaments()
    choice()
    save_filaments(filaments)
