"""
Reusable UI Components
Provides styled widgets for the application.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QTextEdit, QFrame, QScrollArea, QGridLayout,
    QComboBox, QSizePolicy, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, Signal, QSize
from PySide6.QtGui import QFont, QColor

from .theme import get_theme


class TouchButton(QPushButton):
    """Large touch-friendly button."""
    
    def __init__(self, text: str = "", parent=None):
        super().__init__(text, parent)
        self.setMinimumHeight(55) # Larger for touch
        self.setCursor(Qt.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        # Shadow effect
        from PySide6.QtWidgets import QGraphicsDropShadowEffect
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(15)
        self.shadow.setColor(QColor(0, 0, 0, 40))
        self.shadow.setOffset(0, 4)
        self.setGraphicsEffect(self.shadow)


class PrimaryButton(TouchButton):
    """Primary action button with accent color."""
    
    def __init__(self, text: str = "", parent=None):
        super().__init__(text, parent)
        self.setProperty("class", "primary")


class NavButton(QPushButton):
    """Navigation sidebar button."""
    
    def __init__(self, text: str = "", icon: str = "", parent=None):
        display_text = f"{icon}  {text}" if icon else text
        super().__init__(display_text, parent)
        self.setProperty("class", "nav")
        self.setMinimumHeight(40)
        self.setCursor(Qt.PointingHandCursor)
        self._selected = False
    
    def set_selected(self, selected: bool):
        """Set the selected state."""
        self._selected = selected
        self.setProperty("selected", "true" if selected else "false")
        self.style().unpolish(self)
        self.style().polish(self)


class CardWidget(QFrame):
    """Card container with rounded corners and shadow."""
    
    clicked = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setProperty("class", "card")
        self.setFrameShape(QFrame.StyledPanel)
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(24, 24, 24, 24) # Increased margins
        self._layout.setSpacing(16)
        self._clickable = False
    
    def set_clickable(self, clickable: bool):
        """Make the card clickable."""
        self._clickable = clickable
        if clickable:
            self.setCursor(Qt.PointingHandCursor)
        else:
            self.setCursor(Qt.ArrowCursor)
    
    def mousePressEvent(self, event):
        if self._clickable:
            self.clicked.emit()
        super().mousePressEvent(event)
    
    def add_widget(self, widget: QWidget):
        """Add a widget to the card."""
        self._layout.addWidget(widget)
    
    def add_layout(self, layout):
        """Add a layout to the card."""
        self._layout.addLayout(layout)


class MenuCard(CardWidget):
    """Menu item card with icon, title, and description."""
    
    def __init__(self, icon: str, title: str, description: str = "", parent=None):
        super().__init__(parent)
        self.set_clickable(True)
        
        # Icon
        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignCenter)
        font = icon_label.font()
        font.setPointSize(get_theme().get_font_size(48)) # Larger icon
        icon_label.setFont(font)
        self.add_widget(icon_label)
        
        # Title
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_font = title_label.font()
        title_font.setPointSize(get_theme().get_font_size(20))
        title_font.setBold(True)
        title_label.setFont(title_font)
        self.add_widget(title_label)
        
        # Description
        if description:
            desc_label = QLabel(description)
            desc_label.setAlignment(Qt.AlignCenter)
            desc_label.setProperty("class", "muted")
            desc_label.setWordWrap(True)
            self.add_widget(desc_label)
        
        self.setMinimumSize(220, 200)


class ElementButton(QPushButton):
    """Button representing a periodic table element."""
    
    element_clicked = Signal(dict)
    
    def __init__(self, element: dict, size: int = None, width: int = 50, height: int = 50, parent=None):
        super().__init__(parent)
        self._element = element
        
        # Determine dimensions
        if size is not None:
             self.w, self.h = size, size
        else:
             self.w, self.h = width, height
        
        symbol = element.get('symbol', '?')
        number = element.get('atomic_number', 0)
        
        # Get dynamic colors
        category = element.get('category', 'Unknown')
        color = get_theme().get_category_color(category)
        accent = get_theme().accent
        
        # Styling rectangle
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                border: 1px solid rgba(0,0,0,0.2);
                border-radius: {max(2, min(self.w, self.h) // 10)}px;
            }}
            QPushButton:hover {{
                border: 2px solid {accent};
                background-color: {color}; 
            }}
        """)
        
        # Use a Grid Layout to overlay text
        # But for perfect control, let's use a specialized layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(1, 1, 1, 1)
        layout.setSpacing(0)
        
        # Top Container for Number
        top_row = QHBoxLayout()
        top_row.setContentsMargins(2, 0, 0, 0)
        num_label = QLabel(str(number))
        num_label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        # Dynamic font for number based on height (smaller)
        num_size = max(6, int(self.h * 0.14))
        num_label.setStyleSheet(f"font-size: {num_size}px; font-weight: bold; color: rgba(0,0,0,0.6); background: transparent;")
        top_row.addWidget(num_label)
        top_row.addStretch() # Push number left
        
        layout.addLayout(top_row)
        
        # Symbol container (takes up space)
        # Symbol container (takes up space)
        sym_label = QLabel(symbol)
        sym_label.setAlignment(Qt.AlignCenter)
        
        # Smaller symbol font size (reduced from 0.42 to 0.35)
        sym_size = int(min(self.w, self.h) * 0.35) 
        margin_adjust = int(self.h * 0.15)
        sym_label.setStyleSheet(f"font-size: {sym_size}px; font-weight: 800; color: #000; background: transparent; margin-top: -{margin_adjust}px;")
        
        layout.addWidget(sym_label)
        
        # Remove default text
        self.setText("")
        self.setFixedSize(self.w, self.h)
        self.setCursor(Qt.PointingHandCursor)
        self.clicked.connect(self._on_click)
        
    def _on_click(self):
        self.element_clicked.emit(self._element)
    
    @property
    def element(self) -> dict:
        return self._element


class PeriodicTableWidget(QWidget):
    """Reusable widget displaying the periodic table."""
    
    elementClicked = Signal(dict)
    
    elementClicked = Signal(dict)
    
    def __init__(self, elements: list, button_size: int = None, button_width: int = 50, button_height: int = 50, show_legend: bool = True, parent=None):
        super().__init__(parent)
        self._elements = elements
        if button_size is not None:
             self._button_width = button_size
             self._button_height = button_size
        else:
             self._button_width = button_width
             self._button_height = button_height
             
        self._element_buttons = []
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2) # Tighter spacing for modern look
        
        if show_legend:
            layout.addWidget(self._create_legend())
        
        # Scrollable area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        
        # Container for grid
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        self._grid_layout = QGridLayout(container)
        self._grid_layout.setSpacing(0)
        self._grid_layout.setContentsMargins(0, 0, 0, 0)
        
        self._populate_grid()
        
        scroll.setWidget(container)
        layout.addWidget(scroll)
        
    def _create_legend(self) -> QWidget:
        """Create simplified category color legend."""
        legend = QFrame()
        layout = QHBoxLayout(legend)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        
        # Just show a few key categories to save space if needed, 
        # or scrollable legend. For now, simple horizontal layout.
        
        categories = [
            ('Alkali metal', 'Alkali'),
            ('Transition metal', 'Transition'),
            ('Nonmetal', 'Nonmetal'),
            ('Halogen', 'Halogen'),
            ('Noble gas', 'Noble'),
        ]
        
        for cat, short_name in categories:
            color = get_theme().get_category_color(cat)
            label = QLabel(f"● {short_name}")
            label.setStyleSheet(f"color: {color}; font-size: 11px; font-weight: bold;")
            layout.addWidget(label)
        
        layout.addStretch()
        return legend
        
    def _populate_grid(self):
        """Populate the grid with element buttons."""
        positions = self._get_element_positions()
        
        for element in self._elements:
            number = element.get('atomic_number', 0)
            if number in positions:
                row, col = positions[number]
                btn = ElementButton(element, width=self._button_width, height=self._button_height)
                btn.element_clicked.connect(self.elementClicked.emit)
                self._grid_layout.addWidget(btn, row, col)
                self._element_buttons.append(btn)
        
        # Placeholders for Lanthanides/Actinides in main table
        # We can add labels or just leave gaps.
        # Adding labels like "57-71" matching standard layout
        
        self._grid_layout.addWidget(QLabel("57-71", alignment=Qt.AlignCenter), 5, 2)
        self._grid_layout.addWidget(QLabel("89-103", alignment=Qt.AlignCenter), 6, 2)

    def _get_element_positions(self) -> dict:
        """Get grid positions for all elements."""
        positions = {}
        
        # Period 1
        positions[1] = (0, 0)   # H
        positions[2] = (0, 17)  # He
        
        # Period 2
        positions[3] = (1, 0)   # Li
        positions[4] = (1, 1)   # Be
        for i, z in enumerate(range(5, 11)):  # B-Ne
            positions[z] = (1, 12 + i)
        
        # Period 3
        positions[11] = (2, 0)  # Na
        positions[12] = (2, 1)  # Mg
        for i, z in enumerate(range(13, 19)):  # Al-Ar
            positions[z] = (2, 12 + i)
        
        # Period 4
        positions[19] = (3, 0) # K
        positions[20] = (3, 1) # Ca
        for i, z in enumerate(range(21, 37)): # Sc-Kr
            positions[z] = (3, 2 + i)
            
        # Period 5
        positions[37] = (4, 0) # Rb
        positions[38] = (4, 1) # Sr
        for i, z in enumerate(range(39, 55)): # Y-Xe
            positions[z] = (4, 2 + i)
        
        # Period 6
        positions[55] = (5, 0)   # Cs
        positions[56] = (5, 1)   # Ba
        # Lanthanides: 57-71 (placed below)
        for i, z in enumerate(range(72, 87)):  # Hf-Rn
            positions[z] = (5, 3 + i)
        
        # Period 7
        positions[87] = (6, 0)   # Fr
        positions[88] = (6, 1)   # Ra
        # Actinides: 89-103 (placed below)
        for i, z in enumerate(range(104, 119)): # Rf-Og
            positions[z] = (6, 3 + i)
        
        # Lanthanides (row 8)
        for i, z in enumerate(range(57, 72)):
            positions[z] = (8, 3 + i)
        
        # Actinides (row 9)
        for i, z in enumerate(range(89, 104)):
            positions[z] = (9, 3 + i)
            
        return positions
        
    def filter_elements(self, query: str):
        """Filter buttons by query."""
        query = query.lower().strip()
        for btn in self._element_buttons:
            elem = btn.element
            match = (query in elem.get('symbol', '').lower() or 
                     query in elem.get('name', '').lower() or
                     query == str(elem.get('atomic_number', '')))
            btn.setVisible(match or not query)


class VirtualKeyboard(QWidget):
    """Virtual on-screen keyboard for touch input."""
    
    keyPressed = Signal(str)
    closeRequested = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        # Use Tool + WindowStaysOnTopHint
        self.setWindowFlags(Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        # Critical: Prevent window from taking focus when shown
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WA_TranslucentBackground, False)
        self.setStyleSheet("""
            VirtualKeyboard {
                background-color: #0f172a;
                border: 2px solid #334155;
                border-radius: 8px;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(4)
        
        # Row 1: Numbers
        num_layout = QHBoxLayout()
        num_layout.setSpacing(4)
        for key in "1234567890":
            num_layout.addWidget(self._create_key(key))
        layout.addLayout(num_layout)
        
        # Row 2: Top Letters
        r1_layout = QHBoxLayout()
        r1_layout.setSpacing(4)
        for key in "QWERTYUIOP":
            r1_layout.addWidget(self._create_key(key))
        layout.addLayout(r1_layout)
        
        # Row 3: Middle Letters
        r2_layout = QHBoxLayout()
        r2_layout.setSpacing(4)
        for key in "ASDFGHJKL":
            r2_layout.addWidget(self._create_key(key))
        layout.addLayout(r2_layout)
        
        # Row 4: Bottom Letters + Symbols
        r3_layout = QHBoxLayout()
        r3_layout.setSpacing(4)
        # Shift/Caps could go here, but let's stick to simple
        for key in "ZXCVBNM":
            r3_layout.addWidget(self._create_key(key))
        
        # Add basic math symbols useful for formulas
        for key in ".-+()":
             r3_layout.addWidget(self._create_key(key, color="#475569"))
             
        layout.addLayout(r3_layout)
        
        # Row 5: Actions
        action_layout = QHBoxLayout()
        action_layout.setSpacing(4)
        
        # Space
        space_btn = QPushButton("SPACE")
        space_btn.setFixedHeight(45)
        space_btn.setFocusPolicy(Qt.NoFocus)
        space_btn.setStyleSheet(self._key_style("#334155", width=100))
        space_btn.clicked.connect(lambda: self.keyPressed.emit(" "))
        action_layout.addWidget(space_btn)
        
        # Backspace
        bs_btn = QPushButton("⌫ CLR")
        bs_btn.setFixedHeight(45)
        bs_btn.setFocusPolicy(Qt.NoFocus)
        bs_btn.setStyleSheet(self._key_style("#b91c1c", width=80))
        bs_btn.clicked.connect(lambda: self.keyPressed.emit("BACKSPACE"))
        action_layout.addWidget(bs_btn)
        
        # Hide/Done
        hide_btn = QPushButton("HIDE")
        hide_btn.setFixedHeight(45)
        hide_btn.setFocusPolicy(Qt.NoFocus)
        hide_btn.setStyleSheet(self._key_style("#059669", width=80))
        hide_btn.clicked.connect(self.closeRequested.emit)
        action_layout.addWidget(hide_btn)
        
        layout.addLayout(action_layout)
        
    def _create_key(self, key: str, color: str = "#334155") -> QPushButton:
        from PySide6.QtWidgets import QLabel, QVBoxLayout
        from PySide6.QtCore import Qt

        btn = QPushButton() # Empty button text
        btn.setFixedSize(40, 45)
        btn.setFocusPolicy(Qt.NoFocus)
        btn.setStyleSheet(self._key_style(color))
        
        # Create a layout on the button to center a label
        btn_layout = QVBoxLayout(btn)
        btn_layout.setContentsMargins(0, 0, 0, 0)
        btn_layout.setSpacing(0)
        
        # Create a label for the text
        label = QLabel(key)
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("""
            QLabel { 
                color: #ffffff; 
                font-family: Arial, sans-serif; 
                font-size: 20px; 
                font-weight: bold;
                background: transparent;
                border: none;
            }
        """)
        label.setAttribute(Qt.WA_TransparentForMouseEvents) # Pass clicks through
        
        btn_layout.addWidget(label)
        
        btn.clicked.connect(lambda checked, k=key: self.keyPressed.emit(k))
        return btn
    
    def _key_style(self, bg_color: str, width: int = None) -> str:
        w_style = f"min-width: {width}px;" if width else ""
        return f"""
            QPushButton {{
                background-color: {bg_color};
                color: #ffffff;
                border: 1px solid rgba(255,255,255,0.3);
                border-radius: 6px;
                font-family: sans-serif;
                font-size: 22px;
                font-weight: bold;
                {w_style}
            }}
            QPushButton:pressed {{
                background-color: #38bdf8;
                color: #000000;
            }}
        """


class InputField(QWidget):
    """Labeled input field with virtual keyboard support."""
    
    textChanged = Signal(str)
    returnPressed = Signal()
    
    # Shared keyboard instance
    _keyboard = None
    
    def __init__(self, label: str = "", placeholder: str = "", parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        if label:
            self._label = QLabel(label)
            self._label.setStyleSheet("font-weight: 600; margin-left: 2px;")
            layout.addWidget(self._label)
        
        self._input = QLineEdit()
        self._input.setPlaceholderText(placeholder)
        self._input.setMinimumHeight(38)
        self._input.textChanged.connect(self.textChanged.emit)
        self._input.returnPressed.connect(self.returnPressed.emit)
        self._input.installEventFilter(self)
        layout.addWidget(self._input)
    
    def eventFilter(self, obj, event):
        """Show virtual keyboard when input receives focus."""
        from PySide6.QtCore import QEvent
        if obj == self._input and event.type() == QEvent.FocusIn:
            self._show_keyboard()
        return super().eventFilter(obj, event)
    
    def _show_keyboard(self):
        """Show the virtual keyboard."""
        if InputField._keyboard is None:
            InputField._keyboard = VirtualKeyboard()
        
        kb = InputField._keyboard
        # Safe disconnect
        try:
            kb.keyPressed.disconnect()
        except (RuntimeError, TypeError):
            pass
            
        try:
            kb.closeRequested.disconnect()
        except (RuntimeError, TypeError):
            pass
        
        kb.keyPressed.connect(self._on_key)
        kb.closeRequested.connect(kb.hide)
        
        # Position keyboard below input
        global_pos = self._input.mapToGlobal(self._input.rect().bottomLeft())
        kb.move(global_pos.x(), global_pos.y() + 5)
        kb.show()
        kb.raise_()  # Ensure keyboard is on top
        kb.activateWindow()  # Force visibility
    
    def _on_key(self, key: str):
        """Handle key press from virtual keyboard."""
        if key == "BACKSPACE":
            text = self._input.text()
            self._input.setText(text[:-1])
        else:
            self._input.insert(key)
    
    def text(self) -> str:
        return self._input.text()
    
    def setText(self, text: str):
        self._input.setText(text)
    
    def clear(self):
        self._input.clear()
    
    def setReadOnly(self, readonly: bool):
        self._input.setReadOnly(readonly)
    
    def setFocus(self):
        self._input.setFocus()


class ResultArea(QWidget):
    """Scrollable area for displaying calculation results."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.NoFrame) # Remove default frame
        self._scroll.setStyleSheet("background: transparent;")
        
        # Wrapped in a card for better visibility of results
        self._card = QFrame()
        self._card.setObjectName("resultCard")
        self._card.setStyleSheet("""
            #resultCard {
                background-color: rgba(0,0,0,0.05); /* Very subtle background */
                border-radius: 12px;
            }
        """)
        
        card_layout = QVBoxLayout(self._card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        
        self._content = QLabel()
        self._content.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self._content.setWordWrap(True)
        self._content.setTextFormat(Qt.RichText)
        self._content.setContentsMargins(20, 20, 20, 20)
        
        card_layout.addWidget(self._content)
        
        self._scroll.setWidget(self._card)
        layout.addWidget(self._scroll)
    
    def set_text(self, text: str):
        """Set plain text content."""
        self._content.setText(text)
    
    def set_html(self, html: str):
        """Set HTML content."""
        self._content.setText(html)
    
    def clear(self):
        """Clear the content."""
        self._content.clear()


class SearchBar(QWidget):
    """Search bar with clear button."""
    
    searchChanged = Signal(str)
    searchSubmitted = Signal(str)
    
    def __init__(self, placeholder: str = "Search...", parent=None):
        super().__init__(parent)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        self._input = QLineEdit()
        self._input.setPlaceholderText(placeholder)
        self._input.setMinimumHeight(45)
        self._input.textChanged.connect(self._on_text_changed)
        self._input.returnPressed.connect(self._on_submit)
        layout.addWidget(self._input)
        
        self._clear_btn = QPushButton("✕")
        self._clear_btn.setFixedSize(45, 45)
        
        error_color = get_theme().error
        
        self._clear_btn.setStyleSheet(f"""
            QPushButton {{
                background: transparent; 
                border: none; 
                color: #888; 
                font-weight: bold;
            }}
            QPushButton:hover {{
                color: {error_color};
                background: rgba(255, 89, 94, 0.1); /* Keep slight reddish tint or use error color alpha if possible */
                border-radius: 22px;
            }}
        """)
        self._clear_btn.clicked.connect(self.clear)
        self._clear_btn.setVisible(False)
        layout.addWidget(self._clear_btn)
    
    def _on_text_changed(self, text: str):
        self._clear_btn.setVisible(bool(text))
        self.searchChanged.emit(text)
    
    def _on_submit(self):
        self.searchSubmitted.emit(self._input.text())
    
    def clear(self):
        self._input.clear()
    
    def text(self) -> str:
        return self._input.text()


class CategoryFilter(QComboBox):
    """Dropdown filter for element categories."""
    
    def __init__(self, categories: list, parent=None):
        super().__init__(parent)
        self.addItem("All Categories", "")
        for cat in categories:
            self.addItem(cat, cat)
        self.setMinimumHeight(45)
    
    def selected_category(self) -> str:
        return self.currentData() or ""


class PageHeader(QWidget):
    """Header widget with title and optional back button."""
    
    backClicked = Signal()
    
    def __init__(self, title: str, show_back: bool = True, parent=None):
        super().__init__(parent)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 15) # Modern spacing
        layout.setSpacing(15)
        
        if show_back:
            # Back Button with text
            back_btn = QPushButton("← Back")
            back_btn.setMinimumHeight(40)
            back_btn.setCursor(Qt.PointingHandCursor)
            back_btn.setStyleSheet("""
                QPushButton {
                    padding: 8px 16px;
                    font-size: 14px;
                    font-weight: 600;
                }
            """)
            back_btn.clicked.connect(self.backClicked.emit)
            layout.addWidget(back_btn)
        
        title_label = QLabel(title)
        title_label.setProperty("class", "title")
        layout.addWidget(title_label)
        
        layout.addStretch()


class BasePage(QWidget):
    """Base class for all pages."""
    
    navigate = Signal(str)  # Signal to navigate to another page
    navigate_with_data = Signal(str, object)  # Signal to navigate with data
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(20, 15, 20, 15) # Spacious for 720x1280
        self._layout.setSpacing(15)
    
    def go_back(self):
        """Navigate back to main menu."""
        self.navigate.emit("main_menu")
    
    def on_show(self):
        """Called when page becomes visible. Override in subclasses."""
        pass
    
    def on_hide(self):
        """Called when page is hidden. Override in subclasses."""
        pass


class ModernMenuCard(CardWidget):
    """Modern menu card - Text Only, Centered, Large."""
    
    def __init__(self, icon: str, title: str, description: str = "", accent_color: str = "", parent=None):
        super().__init__(parent)
        self.set_clickable(True)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding) # Fill space
        
        # Determine accent color
        if not accent_color:
            from .theme import get_theme
            accent_color = get_theme().accent
        else:
            from .theme import get_theme

        # Parse hex to RGB for transparent backgrounds
        r, g, b = 128, 128, 128
        if accent_color.startswith('#') and len(accent_color) == 7:
            try:
                r = int(accent_color[1:3], 16)
                g = int(accent_color[3:5], 16)
                b = int(accent_color[5:7], 16)
            except ValueError:
                pass

        # Chemical "Glass" Theme Styling
        self.setStyleSheet(f"""
            QFrame[class="card"] {{
                background-color: rgba({r}, {g}, {b}, 0.1);
                border: 2px solid rgba({r}, {g}, {b}, 0.3);
                border-radius: 20px;
            }}
            QFrame[class="card"]:hover {{
                background-color: rgba({r}, {g}, {b}, 0.25);
                border: 4px solid {accent_color};
                margin-top: -4px;
            }}
        """)
        
        # Add a subtle glow/shadow
        from PySide6.QtWidgets import QGraphicsDropShadowEffect
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(20)
        self.shadow.setColor(QColor(r, g, b, 60))
        self.shadow.setOffset(0, 5)
        self.setGraphicsEffect(self.shadow)
        
        # Layout for 720x1280
        self._layout.setContentsMargins(30, 30, 30, 30)
        self._layout.setSpacing(15)
        self._layout.setAlignment(Qt.AlignCenter)
        
        # Title
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_font = title_label.font()
        title_font.setPointSize(32) # Massive Title
        title_font.setBold(True)
        title_font.setLetterSpacing(QFont.AbsoluteSpacing, 0.5)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {accent_color}; background: transparent; border: none;")
        self.add_widget(title_label)
        
        # Description
        if description:
            desc_label = QLabel(description)
            desc_label.setAlignment(Qt.AlignCenter)
            desc_label.setWordWrap(True)
            from .theme import get_theme
            # Using slightly brighter text for better readability on tinted bg
            desc_label.setStyleSheet(f"color: {get_theme().text_primary}; font-size: 18px; font-weight: 500; background: transparent; border: none;")
            self.add_widget(desc_label)
        
        # Force a minimum height to make better use of space
        self.setMinimumHeight(180)
