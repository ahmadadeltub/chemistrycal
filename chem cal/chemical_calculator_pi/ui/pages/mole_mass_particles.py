"""
Mole/Mass/Particles Converter Page
Converts between moles, mass, and number of particles.
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget
from core.formula_parser import parse_formula, validate_elements
from core.calculations import (
    calculate_molar_mass, moles_to_mass, mass_to_moles,
    moles_to_particles, particles_to_moles, AVOGADRO
)
from core.storage import ElementsDatabase, HistoryManager
from core.validators import validate_formula, validate_positive_number, format_number, format_scientific


class MoleMassParticlesPage(BasePage):
    """Mole/Mass/Particles converter page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = ElementsDatabase()
        self._history = HistoryManager()
        self._molar_mass = 0
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Mole ↔ Mass ↔ Particles")
        header.backClicked.connect(lambda: self.navigate.emit("calculators_menu"))
        self._layout.addWidget(header)
        
        # Formula input
        formula_card = CardWidget()
        self._formula_input = InputField("Chemical Formula (for molar mass)", "e.g., H2O, NaCl")
        self._formula_input.returnPressed.connect(self._update_molar_mass)
        formula_card.add_widget(self._formula_input)
        
        self._molar_mass_label = QLabel("Molar Mass: Not calculated")
        formula_card.add_widget(self._molar_mass_label)
        
        update_btn = PrimaryButton("Update Molar Mass")
        update_btn.clicked.connect(self._update_molar_mass)
        formula_card.add_widget(update_btn)
        
        self._layout.addWidget(formula_card)
        
        # Conversion input
        convert_card = CardWidget()
        
        input_row = QHBoxLayout()
        
        self._value_input = InputField("Value", "Enter a number")
        input_row.addWidget(self._value_input, 2)
        
        unit_layout = QVBoxLayout()
        unit_layout.addWidget(QLabel("From Unit"))
        self._unit_combo = QComboBox()
        self._unit_combo.addItems(["Moles (mol)", "Mass (g)", "Particles"])
        self._unit_combo.setMinimumHeight(45)
        unit_layout.addWidget(self._unit_combo)
        input_row.addLayout(unit_layout, 1)
        
        convert_card.add_layout(input_row)
        
        btn_layout = QHBoxLayout()
        convert_btn = PrimaryButton("Convert")
        convert_btn.clicked.connect(self._convert)
        btn_layout.addWidget(convert_btn)
        
        clear_btn = PrimaryButton("Clear")
        clear_btn.clicked.connect(self._clear)
        btn_layout.addWidget(clear_btn)
        
        convert_card.add_layout(btn_layout)
        self._layout.addWidget(convert_card)
        
        # Info
        info = QLabel(f"Avogadro's Number: {format_scientific(AVOGADRO)} particles/mol")
        info.setProperty("class", "muted")
        self._layout.addWidget(info)
        
        # Results
        self._results = ResultArea()
        self._layout.addWidget(self._results)
    
    def _update_molar_mass(self):
        """Update molar mass from formula."""
        formula = self._formula_input.text().strip()
        if not formula:
            self._molar_mass = 0
            self._molar_mass_label.setText("Molar Mass: Not calculated")
            return
        
        try:
            element_counts = parse_formula(formula)
            error = validate_elements(element_counts, self._db.symbols)
            if error:
                self._show_error(error)
                return
            
            self._molar_mass, _ = calculate_molar_mass(element_counts, self._db.atomic_masses)
            self._molar_mass_label.setText(f"Molar Mass: {format_number(self._molar_mass, 4)} g/mol")
            self._molar_mass_label.setStyleSheet("color: #06d6a0;")
            
        except Exception as e:
            self._show_error(str(e))
    
    def _convert(self):
        """Perform the conversion."""
        if self._molar_mass <= 0:
            self._show_error("Please enter a valid formula first to get molar mass.")
            return
        
        value_text = self._value_input.text()
        valid, value, error = validate_positive_number(value_text, "Value")
        if not valid:
            self._show_error(error)
            return
        
        unit = self._unit_combo.currentText()
        formula = self._formula_input.text().strip()
        
        try:
            if "Moles" in unit:
                moles = value
                mass = moles_to_mass(moles, self._molar_mass)
                particles = moles_to_particles(moles)
                html = self._format_from_moles(formula, moles, mass, particles)
            
            elif "Mass" in unit:
                mass = value
                moles = mass_to_moles(mass, self._molar_mass)
                particles = moles_to_particles(moles)
                html = self._format_from_mass(formula, mass, moles, particles)
            
            else:  # Particles
                particles = value
                moles = particles_to_moles(particles)
                mass = moles_to_mass(moles, self._molar_mass)
                html = self._format_from_particles(formula, particles, moles, mass)
            
            self._results.set_html(html)
            
            self._history.add({
                'type': 'mole_converter',
                'formula': formula,
                'input_value': value,
                'input_unit': unit
            })
            
        except Exception as e:
            self._show_error(str(e))
    
    def _format_from_moles(self, formula, moles, mass, particles):
        return f"""
        <h3 style="color: #4cc9f0;">Converting {format_number(moles)} moles of {formula}</h3>
        <hr>
        <h4>Step 1: Moles → Mass</h4>
        <p>Mass = moles × molar mass</p>
        <p>Mass = {format_number(moles)} mol × {format_number(self._molar_mass, 4)} g/mol</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Mass = {format_number(mass, 4)} g</b></p>
        <hr>
        <h4>Step 2: Moles → Particles</h4>
        <p>Particles = moles × Avogadro's number</p>
        <p>Particles = {format_number(moles)} mol × {format_scientific(AVOGADRO)}</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Particles = {format_scientific(particles)}</b></p>
        """
    
    def _format_from_mass(self, formula, mass, moles, particles):
        return f"""
        <h3 style="color: #4cc9f0;">Converting {format_number(mass)} g of {formula}</h3>
        <hr>
        <h4>Step 1: Mass → Moles</h4>
        <p>Moles = mass ÷ molar mass</p>
        <p>Moles = {format_number(mass)} g ÷ {format_number(self._molar_mass, 4)} g/mol</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Moles = {format_number(moles, 6)} mol</b></p>
        <hr>
        <h4>Step 2: Moles → Particles</h4>
        <p>Particles = moles × Avogadro's number</p>
        <p>Particles = {format_number(moles, 6)} mol × {format_scientific(AVOGADRO)}</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Particles = {format_scientific(particles)}</b></p>
        """
    
    def _format_from_particles(self, formula, particles, moles, mass):
        return f"""
        <h3 style="color: #4cc9f0;">Converting {format_scientific(particles)} particles of {formula}</h3>
        <hr>
        <h4>Step 1: Particles → Moles</h4>
        <p>Moles = particles ÷ Avogadro's number</p>
        <p>Moles = {format_scientific(particles)} ÷ {format_scientific(AVOGADRO)}</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Moles = {format_number(moles, 6)} mol</b></p>
        <hr>
        <h4>Step 2: Moles → Mass</h4>
        <p>Mass = moles × molar mass</p>
        <p>Mass = {format_number(moles, 6)} mol × {format_number(self._molar_mass, 4)} g/mol</p>
        <p style="color: #06d6a0; font-size: 18px;"><b>Mass = {format_number(mass, 4)} g</b></p>
        """
    
    def _show_error(self, message: str):
        html = f'<p style="color: #ef476f; font-size: 16px;">⚠️ {message}</p>'
        self._results.set_html(html)
    
    def _clear(self):
        self._value_input.clear()
        self._results.clear()
