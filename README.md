# 📏 Unit Converter

A simple, beginner-friendly Python unit converter that converts between common units of measurement. Perfect for learning Python basics while building something useful!

## 🚀 Features

- **Length Conversion** - Meters ↔ Feet
- **Weight Conversion** - Kilograms ↔ Pounds  
- **Temperature Conversion** - Celsius ↔ Fahrenheit
- **Volume Conversion** - Liters ↔ Gallons
- **User-Friendly Menu** - Easy navigation
- **Error Handling** - Prevents crashes from invalid input
- **No Dependencies** - Uses only Python standard library

## 📋 Prerequisites

- Python 3.6 or higher
- No additional packages required!

## 🎯 Quick Start

1. **Download the script**
```bash
# Clone the repository
git clone https://github.com/yourusername/unit-converter.git

# Or download directly
curl -O https://raw.githubusercontent.com/yourusername/unit-converter/main/unit_converter.py
```

2. **Run the program**
```bash
python unit_converter.py
```

3. **Follow the menu prompts** to convert between units!

## 💻 Usage Example

```
========================================
          SIMPLE UNIT CONVERTER
========================================
1. Length (meters <-> feet)
2. Weight (kilograms <-> pounds)
3. Temperature (Celsius <-> Fahrenheit)
4. Volume (liters <-> gallons)
5. Exit
========================================
Enter your choice (1-5): 1

--- LENGTH CONVERTER ---
1. Meters to Feet
2. Feet to Meters
Choose (1 or 2): 1
Enter meters: 10
✅ 10.0 meters = 32.81 feet

Press Enter to continue...
```

## 📦 Conversion Factors

| Category | Conversion | Formula |
|----------|------------|---------|
| Length | Meters → Feet | `feet = meters × 3.28084` |
| Length | Feet → Meters | `meters = feet ÷ 3.28084` |
| Weight | Kilograms → Pounds | `pounds = kg × 2.20462` |
| Weight | Pounds → Kilograms | `kg = pounds ÷ 2.20462` |
| Temperature | Celsius → Fahrenheit | `°F = (°C × 9/5) + 32` |
| Temperature | Fahrenheit → Celsius | `°C = (°F - 32) × 5/9` |
| Volume | Liters → Gallons | `gallons = liters ÷ 3.78541` |
| Volume | Gallons → Liters | `liters = gallons × 3.78541` |

## 📁 Project Structure

```
unit-converter/
│
├── unit_converter.py      # Main program file
├── README.md              # This file
├── .gitignore             # Git ignore file
└── LICENSE                # MIT License
```

## 🎓 Learning Outcomes

This project helps you learn:
- ✅ Functions and modular code
- ✅ User input handling
- ✅ Basic arithmetic operations
- ✅ Menu systems and program flow
- ✅ Error handling with try/except
- ✅ String formatting (f-strings)
- ✅ While loops and conditionals

## 🔧 Code Overview

```python
# Main functions:
- show_menu()        # Display the main menu
- length_converter() # Handle length conversions
- weight_converter() # Handle weight conversions
- temperature_converter() # Handle temperature conversions
- volume_converter() # Handle volume conversions
- get_float_input()  # Safely get numeric input
- main()            # Main program loop
```

## ⚡ Error Handling

The program includes robust error handling:
- Invalid numbers (letters instead of digits)
- Division by zero protection
- Invalid menu choices
- Graceful program exit

## 🚀 Next Steps / Enhancements

Want to make it better? Try adding:

- [ ] More units (inches, miles, kilometers)
- [ ] Conversion history feature
- [ ] Save results to a file
- [ ] GUI interface with tkinter
- [ ] Currency converter with live rates
- [ ] Batch conversion mode
- [ ] Unit categories (area, speed, time)

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Fairuz MFI**
- GitHub: [@mobrahi](https://github.com/mobrahi)
- Twitter: [@faairuz](https://twitter.com/faairuz)
- Project Link: [https://github.com/mobrahi/unit_converter](https://github.com/mobrahi/unit_converter)

## 🙏 Acknowledgments

- Inspired by the need for quick, simple unit conversions
- Built as a learning project for Python beginners
- Thanks to all contributors and users

## ⭐ Support

If you find this project helpful, please give it a ⭐ on GitHub!

---

**Made with ❤️ and Python**
