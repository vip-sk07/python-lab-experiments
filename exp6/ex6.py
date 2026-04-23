elements = [
    "Hydrogen", "Helium", "Lithium", "Beryllium", "Boron", "Carbon", "Nitrogen",
    "Oxygen", "Fluorine", "Neon", "Sodium", "Magnesium", "Aluminum", "Silicon",
    "Phosphorus", "Sulfur", "Chlorine", "Argon", "Potassium", "Calcium", "Scandium",
    "Titanium", "Vanadium", "Chromium", "Manganese", "Iron", "Cobalt", "Nickel",
    "Copper", "Zinc", "Gallium", "Germanium", "Arsenic", "Selenium", "Bromine",
    "Krypton", "Rubidium", "Strontium", "Yttrium", "Zirconium", "Niobium",
    "Molybdenum", "Technetium", "Ruthenium", "Rhodium", "Palladium", "Silver",
    "Cadmium", "Indium", "Tin", "Antimony", "Tellurium", "Iodine", "Xenon",
    "Cesium", "Barium", "Lanthanum", "Cerium", "Praseodymium", "Neodymium",
    "Promethium", "Samarium", "Europium", "Gadolinium", "Terbium", "Dysprosium",
    "Holmium", "Erbium", "Thulium", "Ytterbium", "Lutetium", "Hafnium",
    "Tantalum", "Tungsten", "Rhenium", "Osmium", "Iridium", "Platinum", "Gold",
    "Mercury", "Thallium", "Lead", "Bismuth", "Polonium", "Astatine", "Radon",
    "Francium", "Radium", "Actinium", "Thorium", "Protactinium", "Uranium",
    "Neptunium", "Plutonium", "Americium", "Curium", "Berkelium", "Californium",
    "Einsteinium", "Fermium", "Mendelevium", "Nobelium", "Lawrencium",
    "Rutherfordium", "Dubnium", "Seaborgium", "Bohrium", "Hassium",
    "Meitnerium", "Darmstadtium", "Roentgenium", "Copernicium", "Nihonium",
    "Flerovium", "Moscovium", "Livermorium", "Tennessine", "Oganesson"
]
def find_longest_sequence(current, remaining):
    last_letter = current[-1].lower()
    best_sequence = [current]

    for elem in remaining:
        if elem.lower().startswith(last_letter):
            new_remaining = [e for e in remaining if e != elem]
            candidate = [current] + find_longest_sequence(elem, new_remaining)
            if len(candidate) > len(best_sequence):
                best_sequence = candidate

    return best_sequence
try:
    start = input("Enter the name of a chemical element: ").capitalize()
    if start not in elements:
        raise ValueError("Invalid element name entered.")
    remaining_elements = [e for e in elements if e != start]
    sequence = find_longest_sequence(start, remaining_elements)
    print("\nLongest sequence starting from", start, ":")
    print(" -> ".join(sequence))
except ValueError as ve:
    print("Error:", ve)
except Exception as e:
    print("Unexpected error occurred:", e)
