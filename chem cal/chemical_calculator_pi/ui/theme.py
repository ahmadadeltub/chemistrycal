"""
Theme Module
Provides theming and styling for the application.
"""

from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import QApplication

# Element category colors - Modernized Palette
CATEGORY_COLORS = {
    'Alkali metal': '#ff595e',       # Red-ish
    'Alkaline earth metal': '#ffca3a', # Yellow-ish
    'Transition metal': '#1982c4',   # Blue
    'Lanthanide': '#4267ac',         # Darker Blue
    'Actinide': '#6a4c93',           # Purple
    'Post-transition metal': '#8ac926', # Green
    'Metalloid': '#2ec4b6',          # Teal
    'Nonmetal': '#a2d2ff',           # Light Blue
    'Halogen': '#ff9f1c',            # Orange
    'Noble gas': '#b5179e',          # Deep Pink/Purple
    'Unknown': '#adb5bd',            # Gray
}

# Font size scales
FONT_SCALES = {
    'small': 0.85,
    'medium': 1.0,
    'large': 1.25,
}


class Theme:
    """Application theme configuration."""
    
    def __init__(self, is_dark: bool = True, font_scale: str = 'medium'):
        self.is_dark = is_dark
        self.font_scale = font_scale
        self._update_colors()
    
    def _update_colors(self):
        """Update color scheme based on theme."""
        if self.is_dark:
            # Deep Science Dark Theme
            self.bg_primary = '#0f172a'      # Deep Slate 900
            self.bg_secondary = '#1e293b'    # Slate 800
            self.bg_card = 'rgba(30, 41, 59, 0.7)' # Semi-transparent Slate
            self.bg_input = '#334155'        # Slate 700
            self.text_primary = '#f8fafc'    # Slate 50
            self.text_secondary = '#cbd5e1'  # Slate 300
            self.text_muted = '#94a3b8'      # Slate 400
            
            self.accent = '#0ea5e9'          # Sky 500 (Electric Blue)
            self.accent_hover = '#38bdf8'    # Sky 400
            self.accent_gradient = 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #0ea5e9, stop:1 #2563eb)'
            
            self.success = '#10b981'         # Emerald 500
            self.warning = '#f59e0b'         # Amber 500
            self.error = '#ef4444'           # Red 500
            
            self.border = '#475569'          # Slate 600
            self.shadow = 'rgba(0, 0, 0, 0.3)'
        else:
            # Clean Lab Light Theme
            self.bg_primary = '#f8fafc'      # Slate 50
            self.bg_secondary = '#ffffff'    # White
            self.bg_card = 'rgba(255, 255, 255, 0.8)'
            self.bg_input = '#f1f5f9'        # Slate 100
            self.text_primary = '#0f172a'    # Slate 900
            self.text_secondary = '#475569'  # Slate 600
            self.text_muted = '#64748b'      # Slate 500
            
            self.accent = '#0284c7'          # Sky 600
            self.accent_hover = '#0ea5e9'    # Sky 500
            self.accent_gradient = 'qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #0284c7, stop:1 #0ea5e9)'
            
            self.success = '#059669'         # Emerald 600
            self.warning = '#d97706'         # Amber 600
            self.error = '#dc2626'           # Red 600
            
            self.border = '#cbd5e1'          # Slate 300
            self.shadow = 'rgba(0, 0, 0, 0.05)'
    
    def set_dark_mode(self, is_dark: bool):
        """Set dark/light mode."""
        self.is_dark = is_dark
        self._update_colors()
    
    def set_font_scale(self, scale: str):
        """Set font scale."""
        if scale in FONT_SCALES:
            self.font_scale = scale
    
    def get_font_size(self, base_size: int) -> int:
        """Get scaled font size."""
        return int(base_size * FONT_SCALES.get(self.font_scale, 1.0))
    
    def get_category_color(self, category: str) -> str:
        """Get color for element category."""
        return CATEGORY_COLORS.get(category, CATEGORY_COLORS['Unknown'])
    
    def get_stylesheet(self) -> str:
        """Generate Qt stylesheet for the theme."""
        # Increased sizes for touch/modern look
        fs16 = self.get_font_size(16)  # Base text
        fs18 = self.get_font_size(18)  # Inputs
        fs24 = self.get_font_size(24)  # Headers
        fs14 = self.get_font_size(14)  # Small text
        fs32 = self.get_font_size(32)  # Large Titles
        
        return f"""
            QMainWindow, QWidget {{
                background-color: {self.bg_primary};
                color: {self.text_primary};
                font-family: 'Inter', 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
                font-size: {fs16}px;
            }}
            
            QLabel {{
                color: {self.text_primary};
                background: transparent;
            }}
            
            QLabel[class="title"] {{
                font-size: {fs32}px;
                font-weight: 800;
                color: {self.accent};
                letter-spacing: -0.5px;
            }}
            
            QLabel[class="subtitle"] {{
                font-size: {fs24}px;
                color: {self.text_secondary};
                font-weight: 500;
                background: transparent;
            }}
            
            QLabel[class="muted"] {{
                color: {self.text_muted};
                font-size: {fs14}px;
            }}
            
            /* Buttons */
            QPushButton {{
                background-color: {self.bg_card};
                color: {self.text_primary};
                border: 1px solid {self.border};
                border-radius: 12px;
                padding: 12px 24px;
                font-size: {fs18}px;
                font-weight: 600;
            }}
            
            QPushButton:hover {{
                background-color: {self.bg_input};
                border-color: {self.accent};
            }}
            
            QPushButton:pressed {{
                background-color: {self.accent};
                color: white;
            }}
            
            QPushButton[class="primary"] {{
                background-color: {self.accent};
                color: white;
                border: none;
                font-weight: 700;
            }}
            
            QPushButton[class="primary"]:hover {{
                background-color: {self.accent_hover};
            }}
            
            /* Navigation Sidebar Buttons */
            QPushButton[class="nav"] {{
                background-color: transparent;
                border: none;
                text-align: left;
                padding: 16px 24px;
                border-radius: 12px;
                margin: 4px 8px;
            }}
            
            QPushButton[class="nav"]:hover {{
                background-color: rgba(255, 255, 255, 0.05);
            }}
            
            QPushButton[class="nav"][selected="true"] {{
                background-color: {self.accent}20;
                color: {self.accent};
                border-left: 4px solid {self.accent};
            }}
            
            /* Inputs */
            QLineEdit, QTextEdit {{
                background-color: {self.bg_input};
                color: {self.text_primary};
                border: 2px solid transparent;
                border-radius: 12px;
                padding: 12px 16px;
                font-size: {fs18}px;
                selection-background-color: {self.accent};
            }}
            
            QLineEdit:focus, QTextEdit:focus {{
                border-color: {self.accent};
                background-color: {self.bg_primary};
            }}
            
            /* ComboBox */
            QComboBox {{
                background-color: {self.bg_input};
                color: {self.text_primary};
                border: 1px solid {self.border};
                border-radius: 12px;
                padding: 10px 16px;
                font-size: {fs16}px;
                min-width: 150px;
            }}
            
            QComboBox::drop-down {{
                border: none;
                width: 30px;
            }}
            
            /* Scrollbars */
            QScrollArea {{
                border: none;
                background: transparent;
            }}
            
            QScrollBar:vertical {{
                background-color: transparent;
                width: 12px;
                margin: 0;
            }}
            
            QScrollBar::handle:vertical {{
                background-color: {self.border};
                border-radius: 6px;
                min-height: 40px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background-color: {self.accent};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0;
            }}
            
            /* Cards */
            QFrame[class="card"] {{
                background-color: {self.bg_card};
                border-radius: 20px;
                border: 1px solid {self.border};
            }}
            
            /* Tooltips */
            QToolTip {{
                background-color: {self.bg_secondary};
                color: {self.text_primary};
                border: 1px solid {self.accent};
                border-radius: 8px;
                padding: 8px;
                font-size: {fs14}px;
            }}
        """


# Global theme instance
_theme = Theme()


def get_theme() -> Theme:
    """Get the global theme instance."""
    return _theme


def apply_theme(app: QApplication = None):
    """Apply theme to the application."""
    if app is None:
        app = QApplication.instance()
    if app:
        app.setStyleSheet(_theme.get_stylesheet())


def set_dark_mode(is_dark: bool, app: QApplication = None):
    """Set application dark/light mode."""
    _theme.set_dark_mode(is_dark)
    apply_theme(app)


def set_font_scale(scale: str, app: QApplication = None):
    """Set application font scale."""
    _theme.set_font_scale(scale)
    apply_theme(app)

