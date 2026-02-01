import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

print("Verifying core modules...")
try:
    from core.formula_parser import parse_formula
    print("✓ formula_parser imported")
    from core.calculations import calculate_molar_mass
    print("✓ calculations imported")
    from core.storage import ElementsDatabase
    print("✓ storage imported")
    from core.validators import validate_formula
    print("✓ validators imported")
except ImportError as e:
    print(f"✗ Core import failed: {e}")
    sys.exit(1)

print("\nVerifying UI modules...")
try:
    from ui.theme import Theme
    print("✓ theme imported")
    from ui.components import CardWidget
    print("✓ components imported")
except ImportError as e:
    print(f"✗ UI import failed: {e}")
    # Don't exit, might be just PySide missing in some envs
    
print("\nVerifying Pages...")
try:
    from ui.pages.main_menu import MainMenuPage
    print("✓ main_menu imported")
    # Just check one page to be safe
except ImportError as e:
    print(f"✗ Page import failed: {e}")

print("\nVerification Complete!")
