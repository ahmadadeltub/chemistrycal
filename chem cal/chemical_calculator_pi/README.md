# Chemical Calculator for Raspberry Pi

A comprehensive, offline chemistry toolkit designed for Raspberry Pi 5 with a 7-inch touchscreen. Built with Python and PySide6.

## Features

- **Periodic Table**: Full 118-element interactive table with search and filtering
- **Chemical Calculators**:
  - Molar Mass (step-by-step breakdown)
  - Percent Composition
  - Mole ↔ Mass ↔ Particles Converter
  - Solution Concentrations (Molarity & Dilution)
  - Gas Laws (Boyle, Charles, Gay-Lussac, Combined)
  - pH / pOH Calculator
- **Converter Tools**: Temperature, Pressure, Volume, Mass
- **Quiz Mode**: Test your knowledge with random questions
- **Settings**: Dark/Light mode, font scaling
- **Data**: Detailed element info, favorites list, calculation history

## Installation

1. **Prerequisites**
   This app requires Python 3.9+ and PySide6.
   
   On Raspberry Pi 5 (Bookworm):
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv libxcb-cursor0
   ```

2. **Setup**
   Clone or copy the project folder to your Pi.
   
   ```bash
   cd chemical_calculator_pi
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

## Usage

### Running the App
```bash
source .venv/bin/activate
python main.py
```

### Touchscreen Tips
- Use large buttons for navigation
- Swipe scrolling is enabled in lists and result areas
- Tap inputs to type (requires physical keyboard or OS virtual keyboard)

## Autostart on Boot (Optional)

To make the app start automatically on Raspberry Pi Desktop:

1. Create an autostart file:
   ```bash
   mkdir -p ~/.config/autostart
   nano ~/.config/autostart/chemical_calculator.desktop
   ```

2. Paste the following (adjust paths as needed):
   ```ini
   [Desktop Entry]
   Type=Application
   Name=Chemical Calculator
   Exec=/home/pi/chemical_calculator_pi/.venv/bin/python /home/pi/chemical_calculator_pi/main.py
   Path=/home/pi/chemical_calculator_pi
   Terminal=false
   StartupNotify=false
   ```

## Project Structure

- `core/`: Application logic (calculations, parsing, simple storage)
- `ui/`: User interface modules
  - `pages/`: Individual screens (periodic table, calculators, etc.)
  - `components.py`: Reusable styled widgets
  - `theme.py`: Styling and color management
- `data/`: JSON data files (elements, quizzes)

## License
MIT License
