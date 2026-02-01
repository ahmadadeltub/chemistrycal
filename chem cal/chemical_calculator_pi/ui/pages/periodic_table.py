"""
Periodic Table Page
Displays all 118 elements in a grid layout - optimized for 800x480.
"""

from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QWidget
)
from PySide6.QtCore import Qt, Signal

from ..components import BasePage, PeriodicTableWidget
from ..theme import get_theme
from core.storage import ElementsDatabase


class PeriodicTablePage(BasePage):
    """Periodic table display page - fits entirely on 800x480."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = ElementsDatabase()
        self._setup_ui()
    
    def _setup_ui(self):
        # Minimal margins for maximum table space (Edge-to-Edge)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(2)
        
        # Compact Header (just back button and title, no search/filter)
        header = QHBoxLayout()
        header.setContentsMargins(5, 5, 5, 5) # Slight padding for header
        header.setSpacing(10)
        
        # Back button with text
        back_btn = QPushButton("← Back")
        back_btn.setMinimumHeight(32)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                padding: 4px 10px;
                font-size: 11px;
                font-weight: 600;
            }
        """)
        back_btn.clicked.connect(self.go_back)
        header.addWidget(back_btn)
        
        title = QLabel("Periodic Table")
        title.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {get_theme().accent};")
        header.addWidget(title)
        header.addStretch()
        
        self._layout.addLayout(header)
        
        # Periodic table widget - 70px * 18 cols = 1260px (Fits 1280px closely)
        # Height: 70px * 9 rows = 630px
        self._table_widget = PeriodicTableWidget(self._db.elements, button_width=70, button_height=70)
        self._table_widget.elementClicked.connect(self._on_element_clicked)
        
        self._layout.addWidget(self._table_widget)
    
    def _on_element_clicked(self, element: dict):
        """Handle element button click."""
        self.navigate_with_data.emit("element_details", element)

