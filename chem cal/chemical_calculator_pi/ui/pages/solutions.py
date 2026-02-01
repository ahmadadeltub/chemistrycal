"""
Solutions Calculator Page
Molarity calculations and dilution (M1V1 = M2V2).
"""

from PySide6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QComboBox, QTabWidget, QWidget
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, InputField, PrimaryButton, ResultArea, CardWidget
from core.calculations import calculate_molarity, calculate_moles_from_molarity, calculate_volume_from_molarity, dilution_equation
from core.storage import HistoryManager
from core.validators import validate_positive_number, format_number


class SolutionsPage(BasePage):
    """Solutions calculator page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._history = HistoryManager()
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Solution Calculations")
        header.backClicked.connect(lambda: self.navigate.emit("calculators_menu"))
        self._layout.addWidget(header)
        
        # Tabs for different calculations
        tabs = QTabWidget()
        tabs.addTab(self._create_molarity_tab(), "Molarity")
        tabs.addTab(self._create_dilution_tab(), "Dilution")
        self._layout.addWidget(tabs)
    
    def _create_molarity_tab(self) -> QWidget:
        """Create molarity calculator tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Calculation type
        card = CardWidget()
        
        solve_layout = QHBoxLayout()
        solve_layout.addWidget(QLabel("Solve for:"))
        self._molarity_solve = QComboBox()
        self._molarity_solve.addItems(["Molarity (M)", "Moles (mol)", "Volume (L)"])
        self._molarity_solve.setMinimumHeight(45)
        self._molarity_solve.currentIndexChanged.connect(self._update_molarity_inputs)
        solve_layout.addWidget(self._molarity_solve)
        card.add_layout(solve_layout)
        
        # Inputs
        self._mol_moles_input = InputField("Moles (mol)", "e.g., 0.5")
        card.add_widget(self._mol_moles_input)
        
        self._mol_volume_input = InputField("Volume (L)", "e.g., 2.0")
        card.add_widget(self._mol_volume_input)
        
        self._mol_molarity_input = InputField("Molarity (M)", "e.g., 0.25")
        card.add_widget(self._mol_molarity_input)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calculate_molarity)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        # Formula reminder
        formula_label = QLabel("Formula: M = mol / L (Molarity = moles ÷ liters)")
        formula_label.setProperty("class", "muted")
        layout.addWidget(formula_label)
        
        self._molarity_results = ResultArea()
        layout.addWidget(self._molarity_results)
        
        self._update_molarity_inputs(0)
        
        return widget
    
    def _update_molarity_inputs(self, index: int):
        """Show/hide inputs based on what we're solving for."""
        solving_for = self._molarity_solve.currentText()
        
        self._mol_molarity_input.setVisible("Molarity" in solving_for)
        self._mol_moles_input.setVisible("Moles" in solving_for or "Molarity" in solving_for)
        self._mol_volume_input.setVisible("Volume" in solving_for or "Molarity" in solving_for)
        
        # Invert: hide the one we're solving for
        if "Molarity" in solving_for:
            self._mol_molarity_input.setVisible(False)
        elif "Moles" in solving_for:
            self._mol_moles_input.setVisible(False)
        else:
            self._mol_volume_input.setVisible(False)
    
    def _calculate_molarity(self):
        """Calculate molarity or solve for unknown."""
        solving_for = self._molarity_solve.currentText()
        
        try:
            if "Molarity" in solving_for:
                valid, moles, err = validate_positive_number(self._mol_moles_input.text(), "Moles")
                if not valid:
                    self._show_molarity_error(err)
                    return
                valid, volume, err = validate_positive_number(self._mol_volume_input.text(), "Volume")
                if not valid:
                    self._show_molarity_error(err)
                    return
                
                result = calculate_molarity(moles, volume)
                html = f"""
                <h3 style="color: #4cc9f0;">Calculating Molarity</h3>
                <hr>
                <p>M = mol ÷ L</p>
                <p>M = {format_number(moles)} mol ÷ {format_number(volume)} L</p>
                <p style="color: #06d6a0; font-size: 20px;"><b>Molarity = {format_number(result, 4)} M</b></p>
                """
                
            elif "Moles" in solving_for:
                valid, molarity, err = validate_positive_number(self._mol_molarity_input.text(), "Molarity")
                if not valid:
                    self._show_molarity_error(err)
                    return
                valid, volume, err = validate_positive_number(self._mol_volume_input.text(), "Volume")
                if not valid:
                    self._show_molarity_error(err)
                    return
                
                result = calculate_moles_from_molarity(molarity, volume)
                html = f"""
                <h3 style="color: #4cc9f0;">Calculating Moles</h3>
                <hr>
                <p>mol = M × L</p>
                <p>mol = {format_number(molarity)} M × {format_number(volume)} L</p>
                <p style="color: #06d6a0; font-size: 20px;"><b>Moles = {format_number(result, 4)} mol</b></p>
                """
                
            else:  # Volume
                valid, moles, err = validate_positive_number(self._mol_moles_input.text(), "Moles")
                if not valid:
                    self._show_molarity_error(err)
                    return
                valid, molarity, err = validate_positive_number(self._mol_molarity_input.text(), "Molarity")
                if not valid:
                    self._show_molarity_error(err)
                    return
                
                result = calculate_volume_from_molarity(moles, molarity)
                html = f"""
                <h3 style="color: #4cc9f0;">Calculating Volume</h3>
                <hr>
                <p>L = mol ÷ M</p>
                <p>L = {format_number(moles)} mol ÷ {format_number(molarity)} M</p>
                <p style="color: #06d6a0; font-size: 20px;"><b>Volume = {format_number(result, 4)} L</b></p>
                """
            
            self._molarity_results.set_html(html)
            
        except Exception as e:
            self._show_molarity_error(str(e))
    
    def _show_molarity_error(self, msg):
        self._molarity_results.set_html(f'<p style="color: #ef476f;">⚠️ {msg}</p>')
    
    def _create_dilution_tab(self) -> QWidget:
        """Create dilution calculator tab (M1V1 = M2V2)."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        card = CardWidget()
        
        info = QLabel("M₁V₁ = M₂V₂ (leave one field empty to solve for it)")
        info.setWordWrap(True)
        card.add_widget(info)
        
        # Grid of inputs
        grid = QHBoxLayout()
        
        left = QVBoxLayout()
        left.addWidget(QLabel("Initial (1)"))
        self._m1_input = InputField("M₁ (M)", "Molarity")
        left.addWidget(self._m1_input)
        self._v1_input = InputField("V₁ (L)", "Volume")
        left.addWidget(self._v1_input)
        grid.addLayout(left)
        
        right = QVBoxLayout()
        right.addWidget(QLabel("Final (2)"))
        self._m2_input = InputField("M₂ (M)", "Molarity")
        right.addWidget(self._m2_input)
        self._v2_input = InputField("V₂ (L)", "Volume")
        right.addWidget(self._v2_input)
        grid.addLayout(right)
        
        card.add_layout(grid)
        
        btn = PrimaryButton("Calculate")
        btn.clicked.connect(self._calculate_dilution)
        card.add_widget(btn)
        
        layout.addWidget(card)
        
        self._dilution_results = ResultArea()
        layout.addWidget(self._dilution_results)
        
        return widget
    
    def _calculate_dilution(self):
        """Calculate dilution equation."""
        inputs = {
            'M1': self._m1_input.text().strip(),
            'V1': self._v1_input.text().strip(),
            'M2': self._m2_input.text().strip(),
            'V2': self._v2_input.text().strip(),
        }
        
        # Find the empty one
        empty_count = sum(1 for v in inputs.values() if not v)
        
        if empty_count != 1:
            self._dilution_results.set_html('<p style="color: #ef476f;">⚠️ Leave exactly ONE field empty (the unknown).</p>')
            return
        
        try:
            kwargs = {}
            for key, val in inputs.items():
                if val:
                    valid, num, err = validate_positive_number(val, key)
                    if not valid:
                        self._dilution_results.set_html(f'<p style="color: #ef476f;">⚠️ {err}</p>')
                        return
                    kwargs[key.lower()] = num
                else:
                    kwargs[key.lower()] = None
            
            unknown, result = dilution_equation(**kwargs)
            
            html = f"""
            <h3 style="color: #4cc9f0;">Dilution Calculation</h3>
            <hr>
            <p>M₁V₁ = M₂V₂</p>
            <p>Solving for {unknown}:</p>
            <p style="color: #06d6a0; font-size: 20px;"><b>{unknown} = {format_number(result, 4)}</b></p>
            """
            
            self._dilution_results.set_html(html)
            
        except Exception as e:
            self._dilution_results.set_html(f'<p style="color: #ef476f;">⚠️ {str(e)}</p>')
