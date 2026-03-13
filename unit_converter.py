# unit_converter.py - Basic Unit Converter

def show_menu():
    """Display the main menu"""
    print("\n" + "="*40)
    print("      SIMPLE UNIT CONVERTER")
    print("="*40)
    print("1. Length (meters <-> feet)")
    print("2. Weight (kilograms <-> pounds)")
    print("3. Temperature (Celsius <-> Fahrenheit)")
    print("4. Volume (liters <-> gallons)")
    print("5. Exit")
    print("="*40)

def length_converter():
    """Convert between meters and feet"""
    print("\n--- LENGTH CONVERTER ---")
    print("1. Meters to Feet")
    print("2. Feet to Meters")
    
    choice = input("Choose (1 or 2): ")
    
    if choice == "1":
        meters = float(input("Enter meters: "))
        feet = meters * 3.28084
        print(f"{meters} meters = {feet:.2f} feet")
    elif choice == "2":
        feet = float(input("Enter feet: "))
        meters = feet / 3.28084
        print(f"{feet} feet = {meters:.2f} meters")
    else:
        print("Invalid choice!")

def weight_converter():
    """Convert between kilograms and pounds"""
    print("\n--- WEIGHT CONVERTER ---")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")
    
    choice = input("Choose (1 or 2): ")
    
    if choice == "1":
        kg = float(input("Enter kilograms: "))
        lbs = kg * 2.20462
        print(f"{kg} kilograms = {lbs:.2f} pounds")
    elif choice == "2":
        lbs = float(input("Enter pounds: "))
        kg = lbs / 2.20462
        print(f"{lbs} pounds = {kg:.2f} kilograms")
    else:
        print("Invalid choice!")

def temperature_converter():
    """Convert between Celsius and Fahrenheit"""
    print("\n--- TEMPERATURE CONVERTER ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    
    choice = input("Choose (1 or 2): ")
    
    if choice == "1":
        celsius = float(input("Enter Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit:.1f}°F")
    elif choice == "2":
        fahrenheit = float(input("Enter Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F = {celsius:.1f}°C")
    else:
        print("Invalid choice!")

def volume_converter():
    """Convert between liters and gallons"""
    print("\n--- VOLUME CONVERTER ---")
    print("1. Liters to Gallons")
    print("2. Gallons to Liters")
    
    choice = input("Choose (1 or 2): ")
    
    if choice == "1":
        liters = float(input("Enter liters: "))
        gallons = liters / 3.78541
        print(f"{liters} liters = {gallons:.2f} gallons")
    elif choice == "2":
        gallons = float(input("Enter gallons: "))
        liters = gallons * 3.78541
        print(f"{gallons} gallons = {liters:.2f} liters")
    else:
        print("Invalid choice!")

# Main program
def main():
    """Main program loop"""
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            length_converter()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            temperature_converter()
        elif choice == "4":
            volume_converter()
        elif choice == "5":
            print("\nThanks for using Unit Converter. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter 1-5.")
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")

# Run the program
if __name__ == "__main__":
    main()