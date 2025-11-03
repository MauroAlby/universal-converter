![Universal Converter](images/converter_example.png)

# Universal Converter v0.1  
### by Mauro Alberto Perugini

## Description
**Universal Converter** is a simple terminal-based Python program that allows you to convert between different measurement units: distance, temperature, mass, length, and time.  
It features an ASCII art title and a clean text-based interface with a tabular menu for intuitive navigation.

---

## Features
The program supports the following conversions:

| Category      | Supported Directions             |
|---------------|----------------------------------|
| Distance      | km ↔ mi                          |
| Temperature   | °C ↔ °F                          |
| Mass          | kg ↔ lb                          |
| Length        | cm ↔ in                          |
| Time          | days ↔ minutes                   |

---

## Code Structure
- **Constants**: defined to maintain readability and precision in conversion factors (`KM_PER_MI`, `LB_PER_KG`, `IN_PER_CM`, `MINUTES_PER_DAYS`).
- **Conversion Functions**: one per measurement type, each with proper error handling (`ValueError`) for invalid options.
- **`handle_conversion()` Function**: manages input, validation, and output logic — eliminating redundancy.
- **Main Menu Loop**: a `while True` loop that displays the interactive menu and allows exit via `q`.

---

## Execution
### Requirements
- Python 3.8 or higher

### Run the program
Clone or download the project, then execute:
```bash
python universal_converter.py
