"""
pH / pOH Calculator Page
Acid-base calculations.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget
from core.calculations import calculate_ph, calculate_poh, ph_to_h_concentration, poh_to_oh_concentration, ph_to_poh, poh_to_ph
from core.validators import validate_positive_number, validate_ph, format_number, format_scientific


class PHPage(BasePage):
    """pH/pOH calculator page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("pH / pOH Calculator")
        header.backClicked.connect(lambda: self.navigate.emit("calculators_menu"))
        self._layout.addWidget(header)
        
        # Input card
        card = CardWidget()
        
        # Calculation type
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("Calculate from:"))
        self._calc_type = QComboBox()
        self._calc_type.addItems([
            "[H⁺] concentration",
            "[OH⁻] concentration", 
            "pH value",
            "pOH value"
        ])
        self._calc_type.setMinimumHeight(45)
        self._calc_type.currentIndexChanged.connect(self._update_input_label)
        type_layout.addWidget(self._calc_type)
        card.add_layout(type_layout)
        
        # Input
        self._value_input = InputField("[H⁺] (mol/L)", "e.g., 0.001 or 1e-7")
        card.add_widget(self._value_input)
        
        btn_layout = QHBoxLayout()
        calc_btn = PrimaryButton("Calculate")
        calc_btn.clicked.connect(self._calculate)
        btn_layout.addWidget(calc_btn)
        
        clear_btn = PrimaryButton("Clear")
        clear_btn.clicked.connect(self._clear)
        btn_layout.addWidget(clear_btn)
        card.add_layout(btn_layout)
        
        self._layout.addWidget(card)
        
        # Warning
        warning = QLabel("⚠️ Note: pH + pOH = 14 is valid at 25°C. Results assume aqueous solution at standard conditions.")
        warning.setWordWrap(True)
        warning.setProperty("class", "muted")
        self._layout.addWidget(warning)
        
        # pH scale reference
        scale = CardWidget()
        scale.add_widget(QLabel("pH Scale Reference:"))
        scale_info = QLabel("0-3: Strong acid | 3-6: Weak acid | 7: Neutral | 8-11: Weak base | 11-14: Strong base")
        scale_info.setWordWrap(True)
        scale.add_widget(scale_info)
        self._layout.addWidget(scale)
        
        # Results
        self._results = ResultArea()
        self._layout.addWidget(self._results)
    
    def _update_input_label(self, index: int):
        """Update input label based on calculation type."""
        labels = [
            "[H⁺] (mol/L)",
            "[OH⁻] (mol/L)",
            "pH",
            "pOH"
        ]
        # Access the internal input widget to update
        self._value_input._label.setText(labels[index])
    
    def _calculate(self):
        """Perform the calculation."""
        calc_type = self._calc_type.currentText()
        value_text = self._value_input.text().strip()
        
        # Handle scientific notation
        value_text = value_text.replace('×', 'e').replace('x', 'e').replace('^', 'e')
        
        try:
            if "concentration" in calc_type:
                valid, value, err = validate_positive_number(value_text, "Concentration")
                if not valid:
                    self._show_error(err)
                    return
            else:
                valid, value, err = validate_ph(value_text, "pH/pOH")
                if not valid:
                    self._show_error(err)
                    return
            
            if "[H⁺]" in calc_type:
                ph = calculate_ph(value)
                poh = ph_to_poh(ph)
                oh = poh_to_oh_concentration(poh)
                html = self._format_from_h(value, ph, poh, oh)
            
            elif "[OH⁻]" in calc_type:
                poh = calculate_poh(value)
                ph = poh_to_ph(poh)
                h = ph_to_h_concentration(ph)
                html = self._format_from_oh(value, poh, ph, h)
            
            elif "pH" in calc_type:
                ph = value
                poh = ph_to_poh(ph)
                h = ph_to_h_concentration(ph)
                oh = poh_to_oh_concentration(poh)
                html = self._format_from_ph(ph, poh, h, oh)
            
            else:  # pOH
                poh = value
                ph = poh_to_ph(poh)
                h = ph_to_h_concentration(ph)
                oh = poh_to_oh_concentration(poh)
                html = self._format_from_poh(poh, ph, h, oh)
            
            self._results.set_html(html)
            
        except Exception as e:
            self._show_error(str(e))
    
    def _format_from_h(self, h, ph, poh, oh):
        return f"""
        <h3 style="color: #4cc9f0;">Calculating from [H⁺]</h3>
        <hr>
        <h4>Step 1: Calculate pH</h4>
        <p>pH = -log₁₀[H⁺]</p>
        <p>pH = -log₁₀({format_scientific(h)})</p>
        <p style="color: #06d6a0;"><b>pH = {format_number(ph, 4)}</b></p>
        <hr>
        <h4>Step 2: Calculate pOH</h4>
        <p>pOH = 14 - pH (at 25°C)</p>
        <p>pOH = 14 - {format_number(ph, 4)}</p>
        <p style="color: #06d6a0;"><b>pOH = {format_number(poh, 4)}</b></p>
        <hr>
        <h4>Step 3: Calculate [OH⁻]</h4>
        <p>[OH⁻] = 10⁻ᵖᴼᴴ</p>
        <p style="color: #06d6a0;"><b>[OH⁻] = {format_scientific(oh)} mol/L</b></p>
        <hr>
        <p><b>Solution is {self._get_acidity(ph)}</b></p>
        """
    
    def _format_from_oh(self, oh, poh, ph, h):
        return f"""
        <h3 style="color: #4cc9f0;">Calculating from [OH⁻]</h3>
        <hr>
        <h4>Step 1: Calculate pOH</h4>
        <p>pOH = -log₁₀[OH⁻]</p>
        <p>pOH = -log₁₀({format_scientific(oh)})</p>
        <p style="color: #06d6a0;"><b>pOH = {format_number(poh, 4)}</b></p>
        <hr>
        <h4>Step 2: Calculate pH</h4>
        <p>pH = 14 - pOH (at 25°C)</p>
        <p>pH = 14 - {format_number(poh, 4)}</p>
        <p style="color: #06d6a0;"><b>pH = {format_number(ph, 4)}</b></p>
        <hr>
        <h4>Step 3: Calculate [H⁺]</h4>
        <p>[H⁺] = 10⁻ᵖᴴ</p>
        <p style="color: #06d6a0;"><b>[H⁺] = {format_scientific(h)} mol/L</b></p>
        <hr>
        <p><b>Solution is {self._get_acidity(ph)}</b></p>
        """
    
    def _format_from_ph(self, ph, poh, h, oh):
        return f"""
        <h3 style="color: #4cc9f0;">Calculating from pH = {format_number(ph, 4)}</h3>
        <hr>
        <h4>Results:</h4>
        <p>pOH = 14 - pH = <b style="color: #06d6a0;">{format_number(poh, 4)}</b></p>
        <p>[H⁺] = 10⁻ᵖᴴ = <b style="color: #06d6a0;">{format_scientific(h)} mol/L</b></p>
        <p>[OH⁻] = 10⁻ᵖᴼᴴ = <b style="color: #06d6a0;">{format_scientific(oh)} mol/L</b></p>
        <hr>
        <p><b>Solution is {self._get_acidity(ph)}</b></p>
        """
    
    def _format_from_poh(self, poh, ph, h, oh):
        return f"""
        <h3 style="color: #4cc9f0;">Calculating from pOH = {format_number(poh, 4)}</h3>
        <hr>
        <h4>Results:</h4>
        <p>pH = 14 - pOH = <b style="color: #06d6a0;">{format_number(ph, 4)}</b></p>
        <p>[H⁺] = 10⁻ᵖᴴ = <b style="color: #06d6a0;">{format_scientific(h)} mol/L</b></p>
        <p>[OH⁻] = 10⁻ᵖᴼᴴ = <b style="color: #06d6a0;">{format_scientific(oh)} mol/L</b></p>
        <hr>
        <p><b>Solution is {self._get_acidity(ph)}</b></p>
        """
    
    def _get_acidity(self, ph: float) -> str:
        """Get description of acidity."""
        if ph < 3:
            return "strongly acidic ⚠️"
        elif ph < 7:
            return "acidic"
        elif ph == 7:
            return "neutral"
        elif ph < 11:
            return "basic (alkaline)"
        else:
            return "strongly basic ⚠️"
    
    def _show_error(self, message: str):
        self._results.set_html(f'<p style="color: #ef476f;">⚠️ {message}</p>')
    
    def _clear(self):
        self._value_input.clear()
        self._results.clear()
