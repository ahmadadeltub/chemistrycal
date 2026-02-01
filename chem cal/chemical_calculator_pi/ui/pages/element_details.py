"""
Element Details Page
Shows detailed information about a selected element.
"""

from PySide6.QtWidgets import (
    QLabel, QVBoxLayout, QHBoxLayout, QGridLayout,
    QWidget, QFrame, QScrollArea
)
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, TouchButton, CardWidget
from ..theme import get_theme
from core.storage import FavoritesManager


class ElementDetailsPage(BasePage):
    """Page showing detailed element information."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._element = None
        self._favorites = FavoritesManager()
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        self._header = PageHeader("Element Details")
        self._header.backClicked.connect(lambda: self.navigate.emit("periodic_table"))
        self._layout.addWidget(self._header)
        
        # Scroll area for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        content = QWidget()
        self._content_layout = QVBoxLayout(content)
        self._content_layout.setSpacing(15)
        
        # Element header card
        self._header_card = CardWidget()
        header_layout = QHBoxLayout()
        
        # Symbol box
        self._symbol_frame = QFrame()
        self._symbol_frame.setFixedSize(100, 100)
        symbol_layout = QVBoxLayout(self._symbol_frame)
        
        self._number_label = QLabel()
        self._number_label.setStyleSheet("font-size: 14px;")
        symbol_layout.addWidget(self._number_label)
        
        self._symbol_label = QLabel()
        self._symbol_label.setStyleSheet("font-size: 36px; font-weight: bold;")
        self._symbol_label.setAlignment(Qt.AlignCenter)
        symbol_layout.addWidget(self._symbol_label)
        
        self._mass_label = QLabel()
        self._mass_label.setStyleSheet("font-size: 12px;")
        self._mass_label.setAlignment(Qt.AlignCenter)
        symbol_layout.addWidget(self._mass_label)
        
        header_layout.addWidget(self._symbol_frame)
        
        # Name and category
        info_layout = QVBoxLayout()
        self._name_label = QLabel()
        self._name_label.setStyleSheet("font-size: 24px; font-weight: bold;")
        info_layout.addWidget(self._name_label)
        
        self._category_label = QLabel()
        self._category_label.setStyleSheet("font-size: 14px;")
        info_layout.addWidget(self._category_label)
        
        # Favorite button
        self._fav_btn = TouchButton("☆ Add to Favorites")
        self._fav_btn.clicked.connect(self._toggle_favorite)
        info_layout.addWidget(self._fav_btn)
        
        header_layout.addLayout(info_layout)
        header_layout.addStretch()
        
        self._header_card.add_layout(header_layout)
        self._content_layout.addWidget(self._header_card)
        
        # Properties grid
        self._props_card = CardWidget()
        props_title = QLabel("Properties")
        props_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self._props_card.add_widget(props_title)
        
        self._props_grid = QGridLayout()
        self._props_grid.setSpacing(10)
        self._props_card.add_layout(self._props_grid)
        self._content_layout.addWidget(self._props_card)
        
        # Description
        self._desc_card = CardWidget()
        desc_title = QLabel("Description")
        desc_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self._desc_card.add_widget(desc_title)
        
        self._desc_label = QLabel()
        self._desc_label.setWordWrap(True)
        self._desc_card.add_widget(self._desc_label)
        self._content_layout.addWidget(self._desc_card)
        
        # Uses
        self._uses_card = CardWidget()
        uses_title = QLabel("Common Uses")
        uses_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self._uses_card.add_widget(uses_title)
        
        self._uses_label = QLabel()
        self._uses_label.setWordWrap(True)
        self._uses_card.add_widget(self._uses_label)
        self._content_layout.addWidget(self._uses_card)
        
        self._content_layout.addStretch()
        
        scroll.setWidget(content)
        self._layout.addWidget(scroll)
    
    def set_element(self, element: dict):
        """Set the element to display."""
        self._element = element
        self._update_display()
    
    def _update_display(self):
        """Update the display with element data."""
        if not self._element:
            return
        
        e = self._element
        theme = get_theme()
        category = e.get('category', 'Unknown')
        color = theme.get_category_color(category)
        
        # Header
        self._symbol_frame.setStyleSheet(f"""
            background-color: {color};
            border-radius: 10px;
            color: #000000;
        """)
        
        self._number_label.setText(str(e.get('atomic_number', '')))
        self._symbol_label.setText(e.get('symbol', '?'))
        self._mass_label.setText(f"{e.get('atomic_mass', 0):.4f}")
        self._name_label.setText(e.get('name', 'Unknown'))
        self._category_label.setText(category)
        
        # Favorite button
        symbol = e.get('symbol', '')
        if self._favorites.is_favorite(symbol):
            self._fav_btn.setText("★ Remove from Favorites")
        else:
            self._fav_btn.setText("☆ Add to Favorites")
        
        # Properties grid
        self._clear_grid()
        
        properties = [
            ("Atomic Number", str(e.get('atomic_number', 'N/A'))),
            ("Atomic Mass", f"{e.get('atomic_mass', 0):.4f} u"),
            ("Group", str(e.get('group', 'N/A'))),
            ("Period", str(e.get('period', 'N/A'))),
            ("State at STP", e.get('state', 'N/A')),
            ("Category", category),
            ("Electronegativity", str(e.get('electronegativity', 'N/A')) if e.get('electronegativity') else 'N/A'),
            ("Electron Config", e.get('electron_config', 'N/A')),
            ("Oxidation States", ', '.join(map(str, e.get('oxidation_states', []))) or 'N/A'),
        ]
        
        for i, (label, value) in enumerate(properties):
            row = i // 2
            col = (i % 2) * 2
            
            name_label = QLabel(f"{label}:")
            name_label.setStyleSheet("font-weight: bold; color: #888;")
            self._props_grid.addWidget(name_label, row, col)
            
            value_label = QLabel(value)
            self._props_grid.addWidget(value_label, row, col + 1)
        
        # Description
        self._desc_label.setText(e.get('description', 'No description available.'))
        
        # Uses
        self._uses_label.setText(e.get('uses', 'No usage information available.'))
    
    def _clear_grid(self):
        """Clear the properties grid."""
        while self._props_grid.count():
            item = self._props_grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
    
    def _toggle_favorite(self):
        """Toggle favorite status."""
        if not self._element:
            return
        
        symbol = self._element.get('symbol', '')
        is_fav = self._favorites.toggle(symbol)
        
        if is_fav:
            self._fav_btn.setText("★ Remove from Favorites")
        else:
            self._fav_btn.setText("☆ Add to Favorites")
