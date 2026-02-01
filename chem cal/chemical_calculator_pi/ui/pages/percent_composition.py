"""
Percent Composition Calculator Page
Calculates mass percentages of each element.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QFrame, QPushButton, QSizePolicy
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget, PeriodicTableWidget
from core.formula_parser import parse_formula, validate_elements
from core.calculations import calculate_percent_composition, calculate_molar_mass
from core.storage import ElementsDatabase, HistoryManager
from core.validators import validate_formula, format_number


class PercentCompositionPage(BasePage):
    """Percent composition calculator page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = ElementsDatabase()
        self._history = HistoryManager()
        self._setup_ui()
    
    def _setup_ui(self):
        # Header - Super Compact
        header = QHBoxLayout()
        header.setContentsMargins(5, 2, 5, 2)
        
        back_btn = QPushButton("← Menu")
        back_btn.setFixedSize(60, 24)
        back_btn.setStyleSheet("font-size: 11px; font-weight: bold; border-radius: 4px; background: rgba(255,255,255,0.1); color: white;")
        back_btn.clicked.connect(lambda: self.navigate.emit("calculators_menu"))
        header.addWidget(back_btn)
        
        title = QLabel("Percent Composition")
        title.setStyleSheet("font-size: 14px; font-weight: bold; color: #0ea5e9;")
        header.addWidget(title)
        
        header.addStretch()
        self._layout.addLayout(header)
        
        # Override BasePage spacing for this specific page
        self._layout.setContentsMargins(2, 5, 2, 5) # Fill screen
        self._layout.setSpacing(5) # Very tight spacing
        
        # Main content layout
        top_row = QHBoxLayout()
        top_row.setSpacing(10) # Reduced spacing
        
        # Left: Input Area
        input_card = CardWidget()
        input_card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        self._formula_input = InputField("Chemical Formula", "Tap elements below...")
        self._formula_input.textChanged.connect(self._calculate_quietly)
        input_card.add_widget(self._formula_input)
        
        btn_layout = QHBoxLayout()
        
        # Custom button styling
        # Custom button styling
        from ..theme import get_theme
        accent = get_theme().accent
        hover = get_theme().accent_hover
        
        btn_style = f"""
            QPushButton {{
                background-color: {accent};
                color: #ffffff;
                border: none;
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
                padding: 5px;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
            QPushButton:pressed {{
                background-color: {get_theme().bg_secondary};
            }}
        """
        
        backspace_btn = QPushButton("⌫")
        backspace_btn.setMinimumSize(50, 35) # Reduced height
        backspace_btn.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        backspace_btn.setStyleSheet(btn_style)
        backspace_btn.clicked.connect(self._backspace)
        btn_layout.addWidget(backspace_btn)

        clear_btn = QPushButton("Clear")
        clear_btn.setMinimumSize(80, 35) # Reduced height
        clear_btn.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        clear_btn.setStyleSheet(btn_style)
        clear_btn.clicked.connect(self._clear)
        btn_layout.addWidget(clear_btn)
        
        # Tight margins for input card
        input_card.layout().setContentsMargins(12, 12, 12, 12)
        
        input_card.add_layout(btn_layout)
        top_row.addWidget(input_card, 1)
        
        # Right: Result Area
        self._results = ResultArea()
        self._results.setMaximumHeight(80) # Very constrained
        self._results._content.setStyleSheet("font-size: 12px; padding: 2px;")
        top_row.addWidget(self._results, 2)
        # Layouts don't support setMaximumHeight, widgets do.
        # But top_row is layout. We rely on children constraints.
        
        self._layout.addLayout(top_row)
        
        # Bottom: Periodic Table
        pt_container = QFrame()
        pt_container.setStyleSheet("background-color: rgba(0,0,0,0.1); border-radius: 12px; padding: 2px;")
        pt_layout = QVBoxLayout(pt_container)
        pt_layout.setContentsMargins(0,0,0,0)
        
        # Grid Settings: 68x68 buttons (fits all elements on 1280x720)
        # Width: 18 * 68 + spacing ≈ 1240px
        # Height: 9 * 68 + spacing ≈ 630px
        self._pt_widget = PeriodicTableWidget(self._db.elements, button_width=68, button_height=68, show_legend=False)
        self._pt_widget.elementClicked.connect(self._add_element)
        
        # Add directly (no centering - fills width)
        pt_layout.addWidget(self._pt_widget)
        
        self._layout.addWidget(pt_container, 1)

    def _add_element(self, element: dict):
        """Add clicked element symbol to input."""
        symbol = element.get('symbol', '')
        current_text = self._formula_input.text()
        self._formula_input.setText(current_text + symbol)

    def _backspace(self):
        """Remove last character."""
        text = self._formula_input.text()
        if text:
            self._formula_input.setText(text[:-1])

    def _calculate_quietly(self):
        """Calculate without showing error popups (for auto-calc)."""
        formula = self._formula_input.text().strip()
        if not formula:
            self._results.clear()
            return

        if len(formula) < 1:
            return
            
        try:
            element_counts = parse_formula(formula)
            error = validate_elements(element_counts, self._db.symbols)
            if error: return
            
            total_mass, _ = calculate_molar_mass(element_counts, self._db.atomic_masses)
            composition = calculate_percent_composition(element_counts, self._db.atomic_masses)
            
            html = self._format_result_compact(formula, total_mass, composition)
            self._results.set_html(html)
            
        except Exception:
            pass

    def _calculate(self):
        self._calculate_quietly()
    
    def _format_result_compact(self, formula: str, total: float, composition: list) -> str:
        """Compact result format."""
        from ..theme import get_theme
        accent = get_theme().accent
        
        html = f"""
        <div style="text-align: left; margin-top: 5px;">
            <div style="display: flex; flex-direction: row; justify-content: space-between; align-items: center;">
                 <h2 style="color: {accent}; margin: 0; font-size: 28px;">{formula}</h2>
                 <span style="color: #bbb; font-size: 18px;">{format_number(total, 4)} g/mol</span>
            </div>
            <hr style="border: 0; border-top: 1px solid rgba(255,255,255,0.2); margin: 5px 0;">
            <table style="width: 100%; font-size: 16px; border-collapse: collapse;">
                <tr style="color: #888; text-align: left; font-size: 12px; text-transform: uppercase;">
                    <th>Elem</th>
                    <th>Mass</th>
                    <th style="text-align: right;">%</th>
                </tr>
        """
        
        for element, mass, percent in composition:
            html += f"""
            <tr style="border-bottom: 1px solid rgba(255,255,255,0.05);">
                <td style="font-weight: 800; padding: 4px 0;">{element}</td>
                <td style="color: #ccc; padding: 4px 0;">{format_number(mass, 2)}</td>
                <td style="text-align: right; font-weight: bold; color: {accent}; padding: 4px 0;">{format_number(percent, 2)}%</td>
            </tr>
            """
        html += "</table></div>"
        return html
        
    def _format_result(self, formula: str, total: float, composition: list) -> str:
        # Kept for compatibility if needed, but using compact now
        return self._format_result_compact(formula, total, composition)
    
    def _show_error(self, message: str):
        html = f'<p style="color: #ef476f; font-size: 16px;">⚠️ {message}</p>'
        self._results.set_html(html)
    
    def _clear(self):
        self._formula_input.clear()
        self._results.clear()
