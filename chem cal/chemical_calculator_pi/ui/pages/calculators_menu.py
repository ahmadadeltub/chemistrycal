"""
Calculators Menu Page
Submenu for all chemistry calculators.
"""

from PySide6.QtWidgets import QGridLayout, QLabel
from PySide6.QtCore import Qt

from ..components import BasePage, PageHeader, MenuCard
from ..theme import get_theme


class CalculatorsMenuPage(BasePage):
    """Submenu page for chemistry calculators."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Chemical Calculators")
        header.backClicked.connect(self.go_back)
        self._layout.addWidget(header)
        
        # Calculator cards
        grid = QGridLayout()
        grid.setSpacing(15)
        
        calculators = [
            ("", "Molar Mass", "Calculate molecular weight", "molar_mass"),
            ("", "Percent Composition", "Mass percentages", "percent_composition"),
            ("", "Mole Converter", "Moles ↔ Mass ↔ Particles", "mole_mass_particles"),
            ("", "Solutions", "Molarity and dilutions", "solutions"),
            ("", "Gas Laws", "Boyle, Charles, Gay-Lussac", "gas_laws"),
            ("", "pH / pOH", "Acid-base calculations", "ph"),
        ]
        
        from ..components import ModernMenuCard
        
        # Colors - Reuse theme colors for visual grouping
        colors = ['#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#ef4444']
        
        for i, (icon, title, desc, page_id) in enumerate(calculators):
            color = colors[i % len(colors)]
            card = ModernMenuCard("", title, desc, accent_color=color)
            card.clicked.connect(lambda pid=page_id: self.navigate.emit(pid))
            row = i // 2
            col = i % 2
            grid.addWidget(card, row, col)
        
        self._layout.addLayout(grid)
        self._layout.addStretch()
