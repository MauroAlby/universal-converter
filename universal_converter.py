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
        return round((value * 9 / 5) + 32, 2)
    if option == "2":
        return round((value - 32) * 5 / 9, 2)
    raise ValueError("option must be '1' or '2'")


def convert_mass(value: float, option: str) -> float:
    """Convert Mass: option '1' = kg -> lb, '2' lb -> kg."""
    if option == "1":
        return round(value * LB_PER_KG, 2)
    if option == "2":
        return round(value / LB_PER_KG, 2)
    raise ValueError("option must be '1' or '2'")


def convert_length(value: float, option: str) -> float:
    """Convert Length: option '1' = cm -> in, '2' in -> cm."""
    if option == "1":
        return round(value / IN_PER_CM, 2)
    if option == "2":
        return round(value * IN_PER_CM, 2)
    raise ValueError("option must be '1' or '2'")


def convert_time(value: float, option: str) -> float:
    """Convert time: '1' = days -> minutes, '2' = minutes -> days."""
    if option == "1":
        return value * MINUTES_PER_DAYS
    if option == "2":
        return round(value / MINUTES_PER_DAYS, 2)
    raise ValueError("option must be '1' or '2'")


def handle_conversion(converter, unit1: str, unit2: str):
    converter_supporting_negative = [convert_temperature]
    print("\nWhat do you want to convert?")
    print(f"[1] {unit1} -> {unit2}")
    print(f"[2] {unit2} -> {unit1}")
    selected_option = input("Select an option (1-2): ").strip()
    if selected_option not in ("1", "2"):
        print("Invalid option\n")
        return
    raw = input("Insert a value (use dot for decimals): ").strip()
    try:
        value = float(raw)
    except ValueError:
        print("Invalid numeric value\n")
        return
    if value < 0 and converter not in converter_supporting_negative:
        print("Value cannot be negative\n")
        return
    result = converter(value, selected_option)
    if selected_option == "1":
        print(f"{value} {unit1} = {result} {unit2}\n")
    else:
        print(f"{value} {unit2} = {result} {unit1}\n")


menu = {
    "1": {
        "description": "Distance (km ↔ mi)",
        "func": convert_distance,
        "unit1": "km",
        "unit2": "mi"
    },
    "2": {
        "description": "Temperature (°C ↔ °F)",
        "func": convert_temperature,
        "unit1": "°C",
        "unit2": "°F"
    },
    "3": {
        "description": "Mass (kg ↔ lb)",
        "func": convert_mass,
        "unit1": "kg",
        "unit2": "lb"
    },
    "4": {
        "description": "Length (cm ↔ in)",
        "func": convert_length,
        "unit1": "cm",
        "unit2": "in"
    },
    "5": {
        "description": "Time (days ↔ minutes)",
        "func": convert_time,
        "unit1": "days",
        "unit2": "minutes"
    },
    "q": {
        "description": "Exit"
    }
}

if __name__ == "__main__":
    print(ascii_art)

    while True:
        print("+------------------------------------------+")
        for option, details in menu.items():
            print(f"| {option:<2} | {details["description"]:<35} |")
        print("+------------------------------------------+")
        choice = input("Select an option or 'q' to exit: ").strip().lower()
        if choice == "q":
            break
        conversion_config = menu.get(choice)
        if conversion_config is None:
            print("Invalid option\n")
            continue
        handle_conversion(conversion_config["func"], conversion_config["unit1"], conversion_config["unit2"])
