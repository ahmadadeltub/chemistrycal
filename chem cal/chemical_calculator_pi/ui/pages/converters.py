"""
Converter Tools Page
Temperature, pressure, volume, mass conversions.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox, QTabWidget, QWidget
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget
from core.calculations import (
    celsius_to_kelvin, kelvin_to_celsius, celsius_to_fahrenheit, fahrenheit_to_celsius,
    fahrenheit_to_kelvin, kelvin_to_fahrenheit,
    atm_to_kpa, kpa_to_atm, atm_to_mmhg, mmhg_to_atm, kpa_to_mmhg, mmhg_to_kpa,
    liters_to_ml, ml_to_liters, grams_to_kg, kg_to_grams
)
from core.validators import validate_number, format_number


class ConvertersPage(BasePage):
    """Unit converter page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Converter Tools")
        header.backClicked.connect(self.go_back)
        self._layout.addWidget(header)
        
        # Tabs
        tabs = QTabWidget()
        tabs.addTab(self._create_temp_tab(), "Temperature")
        tabs.addTab(self._create_pressure_tab(), "Pressure")
        tabs.addTab(self._create_volume_tab(), "Volume")
        tabs.addTab(self._create_mass_tab(), "Mass")
        self._layout.addWidget(tabs)
    
    def _create_temp_tab(self) -> QWidget:
        """Temperature converter tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        
        # Input row
        input_layout = QHBoxLayout()
        
        self._temp_input = InputField("Value", "Enter temperature")
        input_layout.addWidget(self._temp_input, 2)
        
        unit_layout = QVBoxLayout()
        unit_layout.addWidget(QLabel("From"))
        self._temp_from = QComboBox()
        self._temp_from.addItems(["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"])
        self._temp_from.setMinimumHeight(45)
        unit_layout.addWidget(self._temp_from)
        input_layout.addLayout(unit_layout, 1)
        
        card.add_layout(input_layout)
        
        btn = PrimaryButton("Convert")
        btn.clicked.connect(self._convert_temp)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        self._temp_result = ResultArea()
        layout.addWidget(self._temp_result)
        
        return widget
    
    def _convert_temp(self):
        """Convert temperature."""
        valid, value, err = validate_number(self._temp_input.text(), "Temperature")
        if not valid:
            self._temp_result.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
            return
        
        from_unit = self._temp_from.currentText()
        
        if "Celsius" in from_unit:
            k = celsius_to_kelvin(value)
            f = celsius_to_fahrenheit(value)
            c = value
        elif "Fahrenheit" in from_unit:
            c = fahrenheit_to_celsius(value)
            k = fahrenheit_to_kelvin(value)
            f = value
        else:  # Kelvin
            c = kelvin_to_celsius(value)
            f = kelvin_to_fahrenheit(value)
            k = value
        
        html = f"""
        <h3 style="color: #4cc9f0;">Temperature Conversion</h3>
        <hr>
        <p style="font-size: 18px;">{format_number(c, 2)} °C</p>
        <p style="font-size: 18px;">{format_number(f, 2)} °F</p>
        <p style="font-size: 18px;">{format_number(k, 2)} K</p>
        <hr>
        <p style="color: #888;">Formulas:</p>
        <p style="color: #888;">°C = (°F − 32) × 5/9</p>
        <p style="color: #888;">K = °C + 273.15</p>
        """
        self._temp_result.set_html(html)
    
    def _create_pressure_tab(self) -> QWidget:
        """Pressure converter tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        
        input_layout = QHBoxLayout()
        
        self._press_input = InputField("Value", "Enter pressure")
        input_layout.addWidget(self._press_input, 2)
        
        unit_layout = QVBoxLayout()
        unit_layout.addWidget(QLabel("From"))
        self._press_from = QComboBox()
        self._press_from.addItems(["atm", "kPa", "mmHg (torr)"])
        self._press_from.setMinimumHeight(45)
        unit_layout.addWidget(self._press_from)
        input_layout.addLayout(unit_layout, 1)
        
        card.add_layout(input_layout)
        
        btn = PrimaryButton("Convert")
        btn.clicked.connect(self._convert_pressure)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        self._press_result = ResultArea()
        layout.addWidget(self._press_result)
        
        return widget
    
    def _convert_pressure(self):
        """Convert pressure."""
        valid, value, err = validate_number(self._press_input.text(), "Pressure")
        if not valid:
            self._press_result.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
            return
        
        from_unit = self._press_from.currentText()
        
        if from_unit == "atm":
            atm = value
            kpa = atm_to_kpa(value)
            mmhg = atm_to_mmhg(value)
        elif from_unit == "kPa":
            atm = kpa_to_atm(value)
            kpa = value
            mmhg = kpa_to_mmhg(value)
        else:  # mmHg
            atm = mmhg_to_atm(value)
            kpa = mmhg_to_kpa(value)
            mmhg = value
        
        html = f"""
        <h3 style="color: #4cc9f0;">Pressure Conversion</h3>
        <hr>
        <p style="font-size: 18px;">{format_number(atm, 4)} atm</p>
        <p style="font-size: 18px;">{format_number(kpa, 4)} kPa</p>
        <p style="font-size: 18px;">{format_number(mmhg, 2)} mmHg</p>
        <hr>
        <p style="color: #888;">1 atm = 101.325 kPa = 760 mmHg</p>
        """
        self._press_result.set_html(html)
    
    def _create_volume_tab(self) -> QWidget:
        """Volume converter tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        
        input_layout = QHBoxLayout()
        
        self._vol_input = InputField("Value", "Enter volume")
        input_layout.addWidget(self._vol_input, 2)
        
        unit_layout = QVBoxLayout()
        unit_layout.addWidget(QLabel("From"))
        self._vol_from = QComboBox()
        self._vol_from.addItems(["Liters (L)", "Milliliters (mL)"])
        self._vol_from.setMinimumHeight(45)
        unit_layout.addWidget(self._vol_from)
        input_layout.addLayout(unit_layout, 1)
        
        card.add_layout(input_layout)
        
        btn = PrimaryButton("Convert")
        btn.clicked.connect(self._convert_volume)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        self._vol_result = ResultArea()
        layout.addWidget(self._vol_result)
        
        return widget
    
    def _convert_volume(self):
        """Convert volume."""
        valid, value, err = validate_number(self._vol_input.text(), "Volume")
        if not valid:
            self._vol_result.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
            return
        
        from_unit = self._vol_from.currentText()
        
        if "Liters" in from_unit:
            liters = value
            ml = liters_to_ml(value)
        else:
            liters = ml_to_liters(value)
            ml = value
        
        html = f"""
        <h3 style="color: #4cc9f0;">Volume Conversion</h3>
        <hr>
        <p style="font-size: 18px;">{format_number(liters, 4)} L</p>
        <p style="font-size: 18px;">{format_number(ml, 2)} mL</p>
        <hr>
        <p style="color: #888;">1 L = 1000 mL</p>
        """
        self._vol_result.set_html(html)
    
    def _create_mass_tab(self) -> QWidget:
        """Mass converter tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        
        input_layout = QHBoxLayout()
        
        self._mass_input = InputField("Value", "Enter mass")
        input_layout.addWidget(self._mass_input, 2)
        
        unit_layout = QVBoxLayout()
        unit_layout.addWidget(QLabel("From"))
        self._mass_from = QComboBox()
        self._mass_from.addItems(["Grams (g)", "Kilograms (kg)"])
        self._mass_from.setMinimumHeight(45)
        unit_layout.addWidget(self._mass_from)
        input_layout.addLayout(unit_layout, 1)
        
        card.add_layout(input_layout)
        
        btn = PrimaryButton("Convert")
        btn.clicked.connect(self._convert_mass)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        self._mass_result = ResultArea()
        layout.addWidget(self._mass_result)
        
        return widget
    
    def _convert_mass(self):
        """Convert mass."""
        valid, value, err = validate_number(self._mass_input.text(), "Mass")
        if not valid:
            self._mass_result.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
            return
        
        from_unit = self._mass_from.currentText()
        
        if "Grams" in from_unit:
            grams = value
            kg = grams_to_kg(value)
        else:
            grams = kg_to_grams(value)
            kg = value
        
        html = f"""
        <h3 style="color: #4cc9f0;">Mass Conversion</h3>
        <hr>
        <p style="font-size: 18px;">{format_number(grams, 4)} g</p>
        <p style="font-size: 18px;">{format_number(kg, 6)} kg</p>
        <hr>
        <p style="color: #888;">1 kg = 1000 g</p>
        """
        self._mass_result.set_html(html)
