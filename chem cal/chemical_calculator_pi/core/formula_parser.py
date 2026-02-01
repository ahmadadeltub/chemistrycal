"""
Chemical Formula Parser
Parses chemical formulas with support for:
- Parentheses (nested up to 2+ levels)
- Subscripts
- Hydrates with dot notation (e.g., CuSO4·5H2O)
"""

import re
from typing import Dict, Optional


def parse_formula(formula: str) -> Dict[str, float]:
    """
    Parse a chemical formula and return element counts.
    
    Args:
        formula: Chemical formula string (e.g., "H2SO4", "Ca(OH)2", "Al2(SO4)3")
    
    Returns:
        Dictionary mapping element symbols to their counts
    
    Raises:
        ValueError: If formula is invalid
    """
    if not formula or not formula.strip():
        raise ValueError("Formula cannot be empty")
    
    # Handle hydrates (dot notation)
    # Examples: CuSO4·5H2O, CuSO4.5H2O, CuSO4*5H2O
    hydrate_pattern = r'[·.*](\d*)(.+)$'
    hydrate_match = re.search(hydrate_pattern, formula)
    
    main_formula = formula
    hydrate_counts = {}
    
    if hydrate_match:
        main_formula = formula[:hydrate_match.start()]
        hydrate_coeff = int(hydrate_match.group(1)) if hydrate_match.group(1) else 1
        hydrate_formula = hydrate_match.group(2)
        hydrate_counts = parse_formula(hydrate_formula)
        hydrate_counts = {k: v * hydrate_coeff for k, v in hydrate_counts.items()}
    
    # Parse main formula
    main_counts = _parse_group(main_formula)
    
    # Merge hydrate counts
    for element, count in hydrate_counts.items():
        main_counts[element] = main_counts.get(element, 0) + count
    
    return main_counts


def _parse_group(formula: str, multiplier: float = 1) -> Dict[str, float]:
    """
    Recursively parse a formula group.
    
    Args:
        formula: Formula string to parse
        multiplier: Multiplier from outer parentheses
    
    Returns:
        Dictionary of element counts
    """
    counts = {}
    i = 0
    
    while i < len(formula):
        char = formula[i]
        
        if char == '(':
            # Find matching closing parenthesis
            depth = 1
            j = i + 1
            while j < len(formula) and depth > 0:
                if formula[j] == '(':
                    depth += 1
                elif formula[j] == ')':
                    depth -= 1
                j += 1
            
            if depth != 0:
                raise ValueError(f"Unmatched parenthesis in formula: {formula}")
            
            # Get the subscript after closing parenthesis
            inner_formula = formula[i+1:j-1]
            sub_start = j
            while j < len(formula) and formula[j].isdigit():
                j += 1
            
            subscript = int(formula[sub_start:j]) if sub_start < j else 1
            
            # Recursively parse inner formula
            inner_counts = _parse_group(inner_formula, subscript * multiplier)
            for element, count in inner_counts.items():
                counts[element] = counts.get(element, 0) + count
            
            i = j
        
        elif char == '[':
            # Handle square brackets similarly
            depth = 1
            j = i + 1
            while j < len(formula) and depth > 0:
                if formula[j] == '[':
                    depth += 1
                elif formula[j] == ']':
                    depth -= 1
                j += 1
            
            if depth != 0:
                raise ValueError(f"Unmatched bracket in formula: {formula}")
            
            inner_formula = formula[i+1:j-1]
            sub_start = j
            while j < len(formula) and formula[j].isdigit():
                j += 1
            
            subscript = int(formula[sub_start:j]) if sub_start < j else 1
            
            inner_counts = _parse_group(inner_formula, subscript * multiplier)
            for element, count in inner_counts.items():
                counts[element] = counts.get(element, 0) + count
            
            i = j
        
        elif char.isupper():
            # Element symbol starts with uppercase
            j = i + 1
            while j < len(formula) and formula[j].islower():
                j += 1
            
            element = formula[i:j]
            
            # Get subscript
            sub_start = j
            while j < len(formula) and formula[j].isdigit():
                j += 1
            
            subscript = int(formula[sub_start:j]) if sub_start < j else 1
            
            counts[element] = counts.get(element, 0) + subscript * multiplier
            i = j
        
        elif char.isdigit():
            # Leading coefficient (shouldn't happen in well-formed formula)
            raise ValueError(f"Unexpected digit at position {i} in formula: {formula}")
        
        elif char.isspace():
            # Skip whitespace
            i += 1
        
        else:
            raise ValueError(f"Unexpected character '{char}' at position {i} in formula: {formula}")
    
    return counts


def validate_elements(element_counts: Dict[str, float], valid_symbols: set) -> Optional[str]:
    """
    Validate that all element symbols in the formula are valid.
    
    Args:
        element_counts: Dictionary of element counts from parse_formula
        valid_symbols: Set of valid element symbols
    
    Returns:
        Error message if invalid, None if valid
    """
    invalid = [e for e in element_counts.keys() if e not in valid_symbols]
    if invalid:
        return f"Unknown element(s): {', '.join(invalid)}"
    return None


def format_formula(element_counts: Dict[str, float]) -> str:
    """
    Format element counts back into a formula string.
    
    Args:
        element_counts: Dictionary of element counts
    
    Returns:
        Formatted formula string
    """
    # Standard order: C, H, then alphabetical for others
    ordered = []
    
    if 'C' in element_counts:
        ordered.append('C')
    if 'H' in element_counts:
        ordered.append('H')
    
    for element in sorted(element_counts.keys()):
        if element not in ordered:
            ordered.append(element)
    
    parts = []
    for element in ordered:
        count = element_counts[element]
        if count == 1:
            parts.append(element)
        elif count == int(count):
            parts.append(f"{element}{int(count)}")
        else:
            parts.append(f"{element}{count:.2f}")
    
    return ''.join(parts)
