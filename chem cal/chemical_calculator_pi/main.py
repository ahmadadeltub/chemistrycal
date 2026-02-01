"""
Chemical Calculator - Main Application Entry Point
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PySide6.QtCore import Qt

# Import UI components
from ui.theme import apply_theme, get_theme
from ui.components import NavButton
from ui.pages.main_menu import MainMenuPage
from ui.pages.periodic_table import PeriodicTablePage
from ui.pages.element_details import ElementDetailsPage
from ui.pages.calculators_menu import CalculatorsMenuPage
from ui.pages.molar_mass import MolarMassPage
from ui.pages.percent_composition import PercentCompositionPage
from ui.pages.mole_mass_particles import MoleMassParticlesPage
from ui.pages.solutions import SolutionsPage
from ui.pages.gas_laws import GasLawsPage
from ui.pages.ph import PHPage
from ui.pages.converters import ConvertersPage
from ui.pages.quiz import QuizPage
from ui.pages.settings import SettingsPage
from ui.pages.about import AboutPage

# Import core
from core.storage import SettingsManager


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Chemical Calculator")
        # Full screen as per user's reference code
        self.showFullScreen()
        
        # Load settings
        self._settings = SettingsManager()
        self._apply_settings()
        
        # Central widget is a stacked widget for page switching
        self._stack = QStackedWidget()
        self.setCentralWidget(self._stack)
        
        # Initialize pages
        self._pages = {}
        self._init_pages()
        
        # Start at main menu
        self.navigate("main_menu")
    
    def _apply_settings(self):
        """Apply startup settings."""
        theme = get_theme()
        theme.set_dark_mode(self._settings.get('theme') == 'dark')
        theme.set_font_scale(self._settings.get('font_size', 'medium'))
        apply_theme(QApplication.instance())
    
    def _init_pages(self):
        """Initialize all application pages."""
        # Map page IDs to classes
        page_classes = {
            'main_menu': MainMenuPage,
            'periodic_table': PeriodicTablePage,
            'element_details': ElementDetailsPage,
            'calculators_menu': CalculatorsMenuPage,
            'molar_mass': MolarMassPage,
            'percent_composition': PercentCompositionPage,
            'mole_mass_particles': MoleMassParticlesPage,
            'solutions': SolutionsPage,
            'gas_laws': GasLawsPage,
            'ph': PHPage,
            'converters': ConvertersPage,
            'quiz': QuizPage,
            'settings': SettingsPage,
            'about': AboutPage
        }
        
        for pid, cls in page_classes.items():
            page = cls()
            page.navigate.connect(self.navigate)
            page.navigate_with_data.connect(self.navigate_with_data)
            self._stack.addWidget(page)
            self._pages[pid] = page
    
    def navigate(self, page_id: str):
        """Navigate to a specific page."""
        if page_id in self._pages:
            page = self._pages[page_id]
            self._stack.setCurrentWidget(page)
            page.on_show()
    
    def navigate_with_data(self, page_id: str, data: object):
        """Navigate to a page and pass data."""
        if page_id in self._pages:
            page = self._pages[page_id]
            
            # Special handling for pages that accept data
            if page_id == 'element_details' and hasattr(page, 'set_element'):
                page.set_element(data)
            
            self._stack.setCurrentWidget(page)
            page.on_show()


def main():
    """Application entry point."""
    app = QApplication(sys.argv)
    app.setApplicationName("Chemical Calculator")
    
    # Create main window
    print("Creating MainWindow...")
    window = MainWindow()
    print("Showing window...")
    window.show()
    
    print("Entering event loop...")
    ret = app.exec()
    print(f"Event loop exited with code {ret}")
    sys.exit(ret)


if __name__ == "__main__":
    main()
