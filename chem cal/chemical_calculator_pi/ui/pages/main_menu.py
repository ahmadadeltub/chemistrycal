"""
Main Menu Page
Home page with navigation cards to all features.
"""

from PySide6.QtWidgets import QGridLayout, QLabel, QVBoxLayout, QWidget, QHBoxLayout, QScrollArea, QFrame, QPushButton, QApplication
from PySide6.QtCore import Qt

from ..components import BasePage, ModernMenuCard
from ..theme import get_theme


class MainMenuPage(BasePage):
    """Main menu page with feature cards."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header Section
        header = QFrame()
        header.setStyleSheet("background: transparent;")
        header_layout = QHBoxLayout(header) # Horizontal Layout
        header_layout.setContentsMargins(20, 10, 20, 10)
        header_layout.setSpacing(10)
        
        # Title (Left)
        title = QLabel("⚗️ Chemical Calculator")
        title.setProperty("class", "title")
        title.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Exit Button (Right, Small)
        exit_btn = QPushButton("EXIT")
        exit_btn.setCursor(Qt.PointingHandCursor)
        exit_btn.setFixedSize(80, 40) # Small fixed size
        exit_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {get_theme().bg_input};
                color: {get_theme().error};
                border: 1px solid {get_theme().error};
                font-weight: bold;
                font-size: 12px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: {get_theme().error};
                color: white;
            }}
        """)
        exit_btn.clicked.connect(lambda: QApplication.instance().quit())
        header_layout.addWidget(exit_btn)
        
        self._layout.addWidget(header)
        
        # Cards Grid - Optimized for 1024x600
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        grid = QGridLayout(container)
        grid.setSpacing(20)
        grid.setContentsMargins(40, 0, 40, 20)
        
        # Colors for different sections
        colors = {
            'pt': '#10b981',      # Green
            'calc': '#3b82f6',    # Blue
            'conv': '#f59e0b',    # Amber
            'quiz': '#8b5cf6',    # Purple
            'set': '#64748b',     # Slate
            'info': '#ec4899',    # Pink
        }
        
        # Feature Cards
        cards_data = [
            ("PERIODIC\nTABLE", "118 Elements", "periodic_table", colors['pt']),
            ("CALCULATORS", "Molar Mass, Gas Laws...", "calculators_menu", colors['calc']),
            ("CONVERTERS", "Temp, Press, Vol", "converters", colors['conv']),
            ("QUIZ MODE", "Test Knowledge", "quiz", colors['quiz']),
            ("SETTINGS", "Theme & Data", "settings", colors['set']),
            ("ABOUT APP", "Info & Credits", "about", colors['info']),
        ]
        
        for i, (title, desc, page_id, color) in enumerate(cards_data):
            card = ModernMenuCard("", title, desc, accent_color=color)
            card.clicked.connect(lambda pid=page_id: self.navigate.emit(pid))
            
            row = i // 2
            col = i % 2
            grid.addWidget(card, row, col)
        
        scroll.setWidget(container)
        self._layout.addWidget(scroll)
