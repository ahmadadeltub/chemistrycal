"""
Gas Laws Calculator Page
Boyle, Charles, Gay-Lussac, and Combined gas laws.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox, QTabWidget, QWidget
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget
from core.calculations import boyles_law, charles_law, gay_lussacs_law, combined_gas_law, celsius_to_kelvin
from core.validators import validate_positive_number, validate_temperature_kelvin, format_number


class GasLawsPage(BasePage):
    """Gas laws calculator page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Gas Laws Calculator")
        header.backClicked.connect(lambda: self.navigate.emit("calculators_menu"))
        self._layout.addWidget(header)
        
        # Tabs
        tabs = QTabWidget()
        tabs.addTab(self._create_boyle_tab(), "Boyle's")
        tabs.addTab(self._create_charles_tab(), "Charles's")
        tabs.addTab(self._create_gay_lussac_tab(), "Gay-Lussac's")
        tabs.addTab(self._create_combined_tab(), "Combined")
        self._layout.addWidget(tabs)
    
    def _create_boyle_tab(self) -> QWidget:
        """Boyle's Law: P1V1 = P2V2"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        card.add_widget(QLabel("P₁V₁ = P₂V₂ (at constant temperature)"))
        card.add_widget(QLabel("Leave one field empty to solve for it."))
        
        grid = QHBoxLayout()
        
        left = QVBoxLayout()
        left.addWidget(QLabel("Initial"))
        self._boyle_p1 = InputField("P₁ (atm)", "Pressure")
        left.addWidget(self._boyle_p1)
        self._boyle_v1 = InputField("V₁ (L)", "Volume")
        left.addWidget(self._boyle_v1)
        grid.addLayout(left)
        
        right = QVBoxLayout()
        right.addWidget(QLabel("Final"))
        self._boyle_p2 = InputField("P₂ (atm)", "Pressure")
        right.addWidget(self._boyle_p2)
        self._boyle_v2 = InputField("V₂ (L)", "Volume")
        right.addWidget(self._boyle_v2)
        grid.addLayout(right)
        
        card.add_layout(grid)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calc_boyle)
        card.add_widget(btn)
        
        layout.addWidget(card)
        self._boyle_result = ResultArea()
        layout.addWidget(self._boyle_result)
        
        return widget
    
    def _calc_boyle(self):
        """Calculate Boyle's law."""
        self._calc_gas_law(
            [self._boyle_p1, self._boyle_v1, self._boyle_p2, self._boyle_v2],
            ['P1', 'V1', 'P2', 'V2'],
            boyles_law,
            self._boyle_result,
            "Boyle's Law: P₁V₁ = P₂V₂"
        )
    
    def _create_charles_tab(self) -> QWidget:
        """Charles's Law: V1/T1 = V2/T2"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        card.add_widget(QLabel("V₁/T₁ = V₂/T₂ (at constant pressure)"))
        card.add_widget(QLabel("Leave one field empty. Temperatures in Kelvin!"))
        
        grid = QHBoxLayout()
        
        left = QVBoxLayout()
        left.addWidget(QLabel("Initial"))
        self._charles_v1 = InputField("V₁ (L)", "Volume")
        left.addWidget(self._charles_v1)
        self._charles_t1 = InputField("T₁ (K)", "Temperature")
        left.addWidget(self._charles_t1)
        grid.addLayout(left)
        
        right = QVBoxLayout()
        right.addWidget(QLabel("Final"))
        self._charles_v2 = InputField("V₂ (L)", "Volume")
        right.addWidget(self._charles_v2)
        self._charles_t2 = InputField("T₂ (K)", "Temperature")
        right.addWidget(self._charles_t2)
        grid.addLayout(right)
        
        card.add_layout(grid)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calc_charles)
        card.add_widget(btn)
        
        layout.addWidget(card)
        self._charles_result = ResultArea()
        layout.addWidget(self._charles_result)
        
        return widget
    
    def _calc_charles(self):
        """Calculate Charles's law."""
        self._calc_gas_law(
            [self._charles_v1, self._charles_t1, self._charles_v2, self._charles_t2],
            ['V1', 'T1', 'V2', 'T2'],
            charles_law,
            self._charles_result,
            "Charles's Law: V₁/T₁ = V₂/T₂",
            temp_fields=['T1', 'T2']
        )
    
    def _create_gay_lussac_tab(self) -> QWidget:
        """Gay-Lussac's Law: P1/T1 = P2/T2"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        card.add_widget(QLabel("P₁/T₁ = P₂/T₂ (at constant volume)"))
        card.add_widget(QLabel("Leave one field empty. Temperatures in Kelvin!"))
        
        grid = QHBoxLayout()
        
        left = QVBoxLayout()
        left.addWidget(QLabel("Initial"))
        self._gl_p1 = InputField("P₁ (atm)", "Pressure")
        left.addWidget(self._gl_p1)
        self._gl_t1 = InputField("T₁ (K)", "Temperature")
        left.addWidget(self._gl_t1)
        grid.addLayout(left)
        
        right = QVBoxLayout()
        right.addWidget(QLabel("Final"))
        self._gl_p2 = InputField("P₂ (atm)", "Pressure")
        right.addWidget(self._gl_p2)
        self._gl_t2 = InputField("T₂ (K)", "Temperature")
        right.addWidget(self._gl_t2)
        grid.addLayout(right)
        
        card.add_layout(grid)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calc_gay_lussac)
        card.add_widget(btn)
        
        layout.addWidget(card)
        self._gl_result = ResultArea()
        layout.addWidget(self._gl_result)
        
        return widget
    
    def _calc_gay_lussac(self):
        """Calculate Gay-Lussac's law."""
        self._calc_gas_law(
            [self._gl_p1, self._gl_t1, self._gl_p2, self._gl_t2],
            ['P1', 'T1', 'P2', 'T2'],
            gay_lussacs_law,
            self._gl_result,
            "Gay-Lussac's Law: P₁/T₁ = P₂/T₂",
            temp_fields=['T1', 'T2']
        )
    
    def _create_combined_tab(self) -> QWidget:
        """Combined Gas Law: (P1V1)/T1 = (P2V2)/T2"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        card.add_widget(QLabel("(P₁V₁)/T₁ = (P₂V₂)/T₂"))
        card.add_widget(QLabel("Leave one field empty. Temperatures in Kelvin!"))
        
        grid = QHBoxLayout()
        
        left = QVBoxLayout()
        left.addWidget(QLabel("Initial"))
        self._comb_p1 = InputField("P₁ (atm)", "Pressure")
        left.addWidget(self._comb_p1)
        self._comb_v1 = InputField("V₁ (L)", "Volume")
        left.addWidget(self._comb_v1)
        self._comb_t1 = InputField("T₁ (K)", "Temperature")
        left.addWidget(self._comb_t1)
        grid.addLayout(left)
        
        right = QVBoxLayout()
        right.addWidget(QLabel("Final"))
        self._comb_p2 = InputField("P₂ (atm)", "Pressure")
        right.addWidget(self._comb_p2)
        self._comb_v2 = InputField("V₂ (L)", "Volume")
        right.addWidget(self._comb_v2)
        self._comb_t2 = InputField("T₂ (K)", "Temperature")
        right.addWidget(self._comb_t2)
        grid.addLayout(right)
        
        card.add_layout(grid)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calc_combined)
        card.add_widget(btn)
        
        layout.addWidget(card)
        self._comb_result = ResultArea()
        layout.addWidget(self._comb_result)
        
        return widget
    
    def _calc_combined(self):
        """Calculate combined gas law."""
        self._calc_gas_law(
            [self._comb_p1, self._comb_v1, self._comb_t1, self._comb_p2, self._comb_v2, self._comb_t2],
            ['P1', 'V1', 'T1', 'P2', 'V2', 'T2'],
            combined_gas_law,
            self._comb_result,
            "Combined Gas Law: (P₁V₁)/T₁ = (P₂V₂)/T₂",
            temp_fields=['T1', 'T2']
        )
    
    def _calc_gas_law(self, inputs, names, law_func, result_widget, title, temp_fields=None):
        """Generic gas law calculator."""
        temp_fields = temp_fields or []
        
        values = {}
        for inp, name in zip(inputs, names):
            text = inp.text().strip()
            if text:
                if name in temp_fields:
                    valid, val, err = validate_temperature_kelvin(text, name)
                else:
                    valid, val, err = validate_positive_number(text, name)
                
                if not valid:
                    result_widget.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
                    return
                values[name.lower()] = val
            else:
                values[name.lower()] = None
        
        # Check exactly one unknown
        unknowns = [k for k, v in values.items() if v is None]
        if len(unknowns) != 1:
            result_widget.set_html('<p style="color: #ef476f;">⚠️ Leave exactly ONE field empty.</p>')
            return
        
        try:
            unknown, result = law_func(**values)
            
            html = f"""
            <h3 style="color: #4cc9f0;">{title}</h3>
            <hr>
            <p>Given values:</p>
            <ul>
            """
            
            for name in names:
                val = values.get(name.lower())
                if val is not None:
                    html += f"<li>{name} = {format_number(val, 4)}</li>"
            
            html += f"""
            </ul>
            <p style="color: #06d6a0; font-size: 20px;"><b>{unknown} = {format_number(result, 4)}</b></p>
            """
            
            result_widget.set_html(html)
            
        except Exception as e:
            result_widget.set_html(f'<p style="color: #ef476f;">⚠️ {str(e)}</p>')
