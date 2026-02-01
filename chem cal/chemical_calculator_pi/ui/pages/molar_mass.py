"""
Molar Mass Calculator Page
Calculates molecular weight from chemical formula.
"""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton, QSizePolicy, QWidget
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget, PeriodicTableWidget
from core.formula_parser import parse_formula, validate_elements
from core.calculations import calculate_molar_mass
from core.storage import ElementsDatabase, HistoryManager
from core.validators import validate_formula, format_number


class MolarMassPage(BasePage):
    """Molar mass calculator page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = ElementsDatabase()
        self._history = HistoryManager()
        self._setup_ui()
    
    def _setup_ui(self):
        # Layout Config - Maximized
        self._layout.setContentsMargins(0, 5, 0, 5)
        self._layout.setSpacing(5)
        
        # --- Scientific Dashboard (Top Section) ---
        # Fixed Height: 70px (Compressed to allow 71px buttons)
        dashboard = QFrame()
        dashboard.setFixedHeight(70)
        dashboard.setStyleSheet("""
            QFrame {
                background-color: #0f172a; /* Slate 900 */
                border-bottom: 2px solid #334155;
            }
        """)
        
        dash_layout = QHBoxLayout(dashboard)
        dash_layout.setContentsMargins(10, 5, 10, 5)
        dash_layout.setSpacing(15)
        
        # 1. Back Button (Leftmost)
        back_btn = QPushButton("←")
        back_btn.setFixedSize(40, 40)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,0.05);
                border: 1px solid rgba(255,255,255,0.1);
                color: #94a3b8;
                font-weight: bold;
                font-size: 18px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.1);
                color: white;
            }
        """)
        back_btn.clicked.connect(lambda: self.navigate.emit("calculators_menu"))
        dash_layout.addWidget(back_btn)
        
        # 2. Formula Input (Center-Left)
        input_container = QWidget()
        input_layout = QVBoxLayout(input_container)
        input_layout.setContentsMargins(0, 2, 0, 2)
        input_layout.setSpacing(0)
        
        label = QLabel("CHEMICAL FORMULA")
        label.setStyleSheet("color: #64748b; font-size: 10px; font-weight: bold; letter-spacing: 1px;")
        input_layout.addWidget(label)
        
        self._formula_input = InputField("", "", parent=None)
        self._formula_input._input.setPlaceholderText("Tap elements...")
        self._formula_input._input.setStyleSheet("""
            QLineEdit {
                border: none;
                background: transparent;
                color: #38bdf8; /* Sky 400 */
                font-size: 32px;
                font-weight: 800;
                padding: 0px;
                font-family: 'Courier New', monospace; /* Scientific feel */
            }
        """)
        self._formula_input._input.setMinimumHeight(40)
        self._formula_input.textChanged.connect(self._calculate_quietly)
        input_layout.addWidget(self._formula_input)
        
        dash_layout.addWidget(input_container, 3) # 30% width
        
        # 3. Result Display (Center-Right)
        result_container = QWidget()
        result_layout = QVBoxLayout(result_container)
        result_layout.setContentsMargins(0, 2, 0, 2)
        result_layout.setSpacing(0)
        
        res_label = QLabel("MOLAR MASS (g/mol)")
        res_label.setStyleSheet("color: #64748b; font-size: 10px; font-weight: bold; letter-spacing: 1px;")
        res_label.setAlignment(Qt.AlignRight)
        result_layout.addWidget(res_label)
        
        self._result_label = QLabel("0.0000")
        self._result_label.setAlignment(Qt.AlignRight)
        self._result_label.setStyleSheet("color: #4ade80; font-size: 36px; font-weight: 800;")
        result_layout.addWidget(self._result_label)
        
        dash_layout.addWidget(result_container, 2) # 20% width
        
        # 4. Controls (Rightmost)
        ctrl_layout = QVBoxLayout()
        ctrl_layout.setSpacing(4)
        
        bs_btn = QPushButton("⌫ DEL")
        bs_btn.setFixedSize(60, 34)
        bs_btn.setCursor(Qt.PointingHandCursor)
        bs_btn.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: white;
                border: none;
                font-weight: bold;
                font-size: 11px;
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #475569; }
        """)
        bs_btn.clicked.connect(self._backspace)
        ctrl_layout.addWidget(bs_btn)
        
        clr_btn = QPushButton("AC")
        clr_btn.setFixedSize(60, 34)
        clr_btn.setCursor(Qt.PointingHandCursor)
        clr_btn.setStyleSheet("""
            QPushButton {
                background-color: #991b1b;
                color: white;
                border: none;
                font-weight: bold;
                font-size: 11px;
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #b91c1c; }
        """)
        clr_btn.clicked.connect(self._clear)
        ctrl_layout.addWidget(clr_btn)
        
        dash_layout.addLayout(ctrl_layout)
        
        self._layout.addWidget(dashboard)
        
        # --- Bottom Section: Periodic Table ---
        # Container for visual separation
        pt_container = QFrame()
        # Use a "lab bench" color
        pt_container.setStyleSheet("background-color: #0f172a; padding: 0px;") 
        pt_layout = QVBoxLayout(pt_container)
        pt_layout.setContentsMargins(0, 0, 0, 0)
        
        # Optimized size: 68x68 Square Buttons (Fits all elements on 1280x720)
        # Width: 18 * 68 + spacing ≈ 1240px. (Fits 1280px)
        # Height: 9 * 68 + spacing ≈ 630px. + 70px Header = ~700px. (Fits 720px)
        self._pt_widget = PeriodicTableWidget(self._db.elements, button_width=68, button_height=68, show_legend=True)
        self._pt_widget.elementClicked.connect(self._add_element)
        
        # Add PT directly (no centering - fills width)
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
        """Calculate and update dashboard."""
        formula = self._formula_input.text().strip()
        if not formula:
            self._result_label.setText("0.0000")
            return
            
        try:
            element_counts = parse_formula(formula)
            error = validate_elements(element_counts, self._db.symbols)
            if error: return
            
            total_mass, _ = calculate_molar_mass(element_counts, self._db.atomic_masses)
            self._result_label.setText(format_number(total_mass, 4))
            
        except Exception:
            self._result_label.setText("Error")
    
    def _clear(self):
        """Clear inputs."""
        self._formula_input.clear()
        self._result_label.setText("0.0000")
