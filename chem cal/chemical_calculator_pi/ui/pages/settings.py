"""
Settings Page
Application configuration settings.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox, QMessageBox, QCheckBox
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, PrimaryButton, CardWidget
from ..theme import set_dark_mode, set_font_scale
from core.storage import SettingsManager, HistoryManager, FavoritesManager


class SettingsPage(BasePage):
    """Application settings page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._settings = SettingsManager()
        self._history = HistoryManager()
        self._favorites = FavoritesManager()
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Settings")
        header.backClicked.connect(self.go_back)
        self._layout.addWidget(header)
        
        # Appearance Settings
        appearance_card = CardWidget()
        appearance_card.add_widget(QLabel("Appearance"))
        
        # Theme
        theme_layout = QHBoxLayout()
        theme_layout.addWidget(QLabel("Theme Mode"))
        self._theme_combo = QComboBox()
        self._theme_combo.addItems(["Dark Mode", "Light Mode"])
        
        current_theme = self._settings.get('theme', 'dark')
        self._theme_combo.setCurrentIndex(0 if current_theme == 'dark' else 1)
        self._theme_combo.currentIndexChanged.connect(self._toggle_theme)
        
        theme_layout.addWidget(self._theme_combo)
        appearance_card.add_layout(theme_layout)
        
        # Font Size
        font_layout = QHBoxLayout()
        font_layout.addWidget(QLabel("Font Size"))
        self._font_combo = QComboBox()
        self._font_combo.addItems(["Small", "Medium", "Large"])
        
        current_font = self._settings.get('font_size', 'medium')
        indices = {'small': 0, 'medium': 1, 'large': 2}
        self._font_combo.setCurrentIndex(indices.get(current_font, 1))
        self._font_combo.currentIndexChanged.connect(self._change_font_size)
        
        font_layout.addWidget(self._font_combo)
        appearance_card.add_layout(font_layout)
        
        self._layout.addWidget(appearance_card)
        
        # Data Management
        data_card = CardWidget()
        data_card.add_widget(QLabel("Data Management"))
        
        # Clear History
        history_layout = QHBoxLayout()
        history_layout.addWidget(QLabel("Calculation History"))
        clear_hist_btn = PrimaryButton("Clear History")
        clear_hist_btn.setMaximumWidth(150)
        clear_hist_btn.clicked.connect(self._clear_history)
        history_layout.addWidget(clear_hist_btn)
        data_card.add_layout(history_layout)
        
        # Clear Favorites
        fav_layout = QHBoxLayout()
        fav_layout.addWidget(QLabel("Favorites List"))
        clear_fav_btn = PrimaryButton("Clear Favorites")
        clear_fav_btn.setMaximumWidth(150)
        clear_fav_btn.clicked.connect(self._clear_favorites)
        fav_layout.addWidget(clear_fav_btn)
        data_card.add_layout(fav_layout)
        
        self._layout.addWidget(data_card)
        
        # About
        about_card = CardWidget()
        about_card.add_widget(QLabel("About Application"))
        about_card.add_widget(QLabel("Version 1.0.0"))
        
        about_btn = PrimaryButton("View Full About Page")
        about_btn.clicked.connect(lambda: self.navigate.emit("about"))
        about_card.add_widget(about_btn)
        
        self._layout.addWidget(about_card)
        
        self._layout.addStretch()
    
    def _toggle_theme(self, index: int):
        """Toggle dark/light theme."""
        is_dark = (index == 0)
        mode = 'dark' if is_dark else 'light'
        
        self._settings.set('theme', mode)
        set_dark_mode(is_dark)
    
    def _change_font_size(self, index: int):
        """Change font size scale."""
        sizes = ['small', 'medium', 'large']
        size = sizes[index]
        
        self._settings.set('font_size', size)
        set_font_scale(size)
    
    def _clear_history(self):
        """Clear calculation history."""
        # In a real app we might show a confirmation dialog
        self._history.clear()
        
        # Show feedback (simple alert using standard QMessageBox doesn't look great with custom theme,
        # so ideally we'd use a custom dialog, but detailed implementation omitted for brevity)
        self._show_info("History Cleared")
    
    def _clear_favorites(self):
        """Clear favorites."""
        self._favorites.clear()
        self._show_info("Favorites Cleared")
        
    def _show_info(self, text):
        # Placeholder for simple feedback
        pass
