import json
from pathlib import Path

APP_DIR = Path.home() / "Library" / "Application Support" / "Filament Tracker"
APP_DIR.mkdir(parents=True, exist_ok=True)

DATA_FILE = APP_DIR / "filaments.json"


def save_filaments(filaments):
    with open(DATA_FILE, "w") as file:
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

def add_filament(filaments, brand, color, material, weight):
    weight = float(weight)
    if weight < 0:
            raise ValueError("Weight cannot be negative.")
    filament = {
        'brand': brand,
        "color": color,
        "material": material,
        "weight": float(weight)
    }
    
    filaments.append(filament)

def remove_filament(filaments, index):
    filaments.pop(index)

def edit_filament(filaments, index, brand, color, material, weight):
    filament = filaments[index]
    weight = float(weight)
    if weight < 0:
            raise ValueError("Weight cannot be negative.")

    filament['brand'] = brand
    filament['color'] = color
    filament['material'] = material
    filament['weight'] = float(weight)
      
def use_filament(filaments, index, used_weight):
    amount = float(used_weight)

    if amount < 0:
        raise ValueError("Used weight cannot be negative.")
    if amount > filaments[index]['weight']:
        raise ValueError("Used weight cannot exceed remaining weight.")

    filaments[index]['weight'] -= amount

def load_filaments():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []