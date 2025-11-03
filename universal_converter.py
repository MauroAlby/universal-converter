ascii_art = r"""
██╗   ██╗███╗   ██╗██╗██╗   ██╗███████╗██████╗ ███████╗ █████╗ ██╗           
██║   ██║████╗  ██║██║██║   ██║██╔════╝██╔══██╗██╔════╝██╔══██╗██║           
██║   ██║██╔██╗ ██║██║██║   ██║█████╗  ██████╔╝███████╗███████║██║           
██║   ██║██║╚██╗██║██║╚██╗ ██╔╝██╔══╝  ██╔══██╗╚════██║██╔══██║██║           
╚██████╔╝██║ ╚████║██║ ╚████╔╝ ███████╗██║  ██║███████║██║  ██║███████╗      
 ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝      
                                                                             
 ██████╗ ██████╗ ███╗   ██╗██╗   ██╗███████╗██████╗ ████████╗███████╗██████╗ 
██╔════╝██╔═══██╗████╗  ██║██║   ██║██╔════╝██╔══██╗╚══██╔══╝██╔════╝██╔══██╗
██║     ██║   ██║██╔██╗ ██║██║   ██║█████╗  ██████╔╝   ██║   █████╗  ██████╔╝
██║     ██║   ██║██║╚██╗██║╚██╗ ██╔╝██╔══╝  ██╔══██╗   ██║   ██╔══╝  ██╔══██╗
╚██████╗╚██████╔╝██║ ╚████║ ╚████╔╝ ███████╗██║  ██║   ██║   ███████╗██║  ██║
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
                                              by Mauro Alberto Perugini v.0.1
 """

menu = {
    "1": "Distance (km ↔ mi)",
    "2": "Temperature (°C ↔ °F)",
    "3": "Mass (kg ↔ lb)",
    "4": "Length (cm ↔ in)",
    "5": "Time (days ↔ minutes)",
    "q": "Exit"
}

KM_PER_MI = 1.609344
LB_PER_KG = 2.20462
IN_PER_CM = 2.54
MINUTES_PER_DAYS = 1440

def convert_distance(value: float, option: str) -> float:
    """Convert distance: option '1' = km -> mi, '2' = mi -> km."""
    if option == "1":
        return round(value / KM_PER_MI, 2)
    if option == "2":
        return round(value * KM_PER_MI, 2)
    raise ValueError("option must be '1' or '2'")

def convert_temperature(value: float, option: str) -> float:
    """Convert temperature: option '1' = °C -> °F, '2' = °F -> °C."""
    if option == "1":
        return round((value * 9/5) + 32, 2)
    if option == "2":
        return round((value - 32) * 5/9, 2)
    raise ValueError("option must be '1' or '2'")

def convert_mass(value: float, option: str) -> float:
    """Convert Mass: option '1' = kg -> lb, '2' lb -> kg."""
    if option == "1":
        return round(value * LB_PER_KG, 2)
    if option == "2":
        return round(value / LB_PER_KG, 2)
    raise ValueError("option must be '1' or '2'")

def convert_length(value: float, option: str) ->float:
    """Convert Length: option '1' = cm -> in, '2' in -> cm."""
    if option == "1":
        return round(value / IN_PER_CM, 2)
    if option == "2":
        return round(value * IN_PER_CM, 2)
    raise ValueError("option must be '1' or '2'")

def convert_time(value: float, option: str) ->float:
    """Convert time: '1' = days -> minutes, '2' = minutes -> days."""
    if option == "1":
        return value * MINUTES_PER_DAYS
    if option == "2":
        return round(value / MINUTES_PER_DAYS, 2)
    raise ValueError("option must be '1' or '2'")

def handle_conversion(converter, unit1, unit2):
    print("\nWhat do you want to convert?")
    print(f"[1] {unit1} -> {unit2}")
    print(f"[2] {unit2} -> {unit1}")
    option = input("Select an option (1-2): ").strip()
    if option not in ("1", "2"):
        print("Invalid option\n")
        return
    raw = input("Insert a value (use dot for decimals): ").strip()
    try:
        value = float(raw)
    except ValueError:
        print("Invalid numeric value\n")
        return
    result = converter(value, option)
    if option == "1":
        print(f"{value} {unit1} = {result} {unit2}\n")
    else:
        print(f"{value} {unit2} = {result} {unit1}\n")


print(ascii_art)


while True:
    print("+------------------------------------------+")
    for key, value in menu.items():
        print(f"| {key:<2} | {value:<35} |")
    print("+------------------------------------------+")
    choice = input("Select an option or 'q' to exit: ").strip().lower()
    if choice == "q":
        break
    if choice not in menu:
        print("Invalid option\n")
        continue

    if choice == "1":
        handle_conversion(convert_distance,"km","mi")
    elif choice == "2":
        handle_conversion(convert_temperature,"°C","°F")
    elif choice == "3":
        handle_conversion(convert_mass,"kg","lb")
    elif choice == "4":
        handle_conversion(convert_length,"cm","in")
    elif choice == "5":
        handle_conversion(convert_time,"days","minutes")
    else:
        print("Please Choose between 1-5 ")
