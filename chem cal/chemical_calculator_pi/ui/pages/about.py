"""
About Page
Application information and credits.
"""

from PySide6.QtWidgets import QLabel, QVBoxLayout
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, CardWidget


class AboutPage(BasePage):
    """About page with app information."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("About")
        header.backClicked.connect(self.go_back)
        self._layout.addWidget(header)
        
        # Info card
        card = CardWidget()
        
        title = QLabel("⚗️ Chemical Calculator")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 10px;")
        card.add_widget(title)
        
        version = QLabel("Version 1.0.0")
        version.setAlignment(Qt.AlignCenter)
        version.setProperty("class", "muted")
        card.add_widget(version)
        
        desc = QLabel("A comprehensive chemistry companion for Raspberry Pi.\nDesigned for students, teachers, and science enthusiasts.\n\nOffline capable with no internet required.")
        desc.setWordWrap(True)
        desc.setAlignment(Qt.AlignCenter)
        desc.setStyleSheet("margin: 20px 0;")
        card.add_widget(desc)
        
        credits_label = QLabel("Created for Raspberry Pi 5 with 7-inch Touchscreen.\nBuilt with Python 3 and PySide6.")
        credits_label.setAlignment(Qt.AlignCenter)
        credits_label.setProperty("class", "muted")
        card.add_widget(credits_label)
        
        # QSTSS Credit
        school_label = QLabel("This App Designed and Created by QSTSS School")
        school_label.setAlignment(Qt.AlignCenter)
        school_label.setStyleSheet("color: #0ea5e9; font-weight: bold; font-size: 16px; margin-top: 15px;")
        card.add_widget(school_label)
        
        self._layout.addWidget(card)
        
        self._layout.addStretch()
