"""
Input Validators
Provides validation functions for user inputs.
"""

from typing import Optional, Tuple


def validate_positive_number(value: str, field_name: str = "Value") -> Tuple[bool, Optional[float], str]:
    """
    Validate that input is a positive number.
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        num = float(value.strip())
        if num <= 0:
            return False, None, f"{field_name} must be positive (greater than 0)"
        return True, num, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_non_negative_number(value: str, field_name: str = "Value") -> Tuple[bool, Optional[float], str]:
    """
    Validate that input is a non-negative number.
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        num = float(value.strip())
        if num < 0:
            return False, None, f"{field_name} cannot be negative"
        return True, num, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_number(value: str, field_name: str = "Value") -> Tuple[bool, Optional[float], str]:
    """
    Validate that input is a valid number (can be negative).
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        num = float(value.strip())
        return True, num, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_temperature_kelvin(value: str, field_name: str = "Temperature") -> Tuple[bool, Optional[float], str]:
    """
    Validate that temperature in Kelvin is valid (> 0).
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        temp = float(value.strip())
        if temp <= 0:
            return False, None, f"{field_name} must be above absolute zero (0 K)"
        return True, temp, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_temperature_celsius(value: str, field_name: str = "Temperature") -> Tuple[bool, Optional[float], str]:
    """
    Validate that temperature in Celsius is valid (> -273.15).
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        temp = float(value.strip())
        if temp < -273.15:
            return False, None, f"{field_name} cannot be below absolute zero (-273.15°C)"
        return True, temp, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_concentration(value: str, field_name: str = "Concentration") -> Tuple[bool, Optional[float], str]:
    """
    Validate concentration value (must be positive).
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    return validate_positive_number(value, field_name)


def validate_ph(value: str, field_name: str = "pH") -> Tuple[bool, Optional[float], str]:
    """
    Validate pH value (typically 0-14, but can extend).
    
    Returns:
        Tuple of (is_valid, parsed_value, error_message)
    """
    try:
        ph = float(value.strip())
        if ph < -1 or ph > 15:
            return False, None, f"{field_name} is typically between 0 and 14"
        return True, ph, ""
    except ValueError:
        return False, None, f"{field_name} must be a valid number"


def validate_formula(formula: str) -> Tuple[bool, str]:
    """
    Basic validation of chemical formula format.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not formula or not formula.strip():
        return False, "Formula cannot be empty"
    
    formula = formula.strip()
    
    # Check for balanced parentheses
    paren_count = 0
    bracket_count = 0
    
    for char in formula:
        if char == '(':
            paren_count += 1
        elif char == ')':
            paren_count -= 1
        elif char == '[':
            bracket_count += 1
        elif char == ']':
            bracket_count -= 1
        
        if paren_count < 0 or bracket_count < 0:
            return False, "Unbalanced parentheses or brackets"
    
    if paren_count != 0 or bracket_count != 0:
        return False, "Unbalanced parentheses or brackets"
    
    # Check for at least one uppercase letter (element symbol)
    if not any(c.isupper() for c in formula):
        return False, "Formula must contain at least one element symbol"
    
    return True, ""


def validate_not_empty(value: str, field_name: str = "Field") -> Tuple[bool, str]:
    """
    Validate that input is not empty.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not value or not value.strip():
        return False, f"{field_name} cannot be empty"
    return True, ""


def format_scientific(value: float, precision: int = 4) -> str:
    """
    Format a number in scientific notation if appropriate.
    
    Args:
        value: The number to format
        precision: Number of significant figures
    
    Returns:
        Formatted string
    """
    if value == 0:
        return "0"
    
    abs_val = abs(value)
    
    if abs_val >= 1e6 or abs_val < 1e-3:
        return f"{value:.{precision}e}"
    else:
        # Remove trailing zeros
        formatted = f"{value:.{precision}f}"
        if '.' in formatted:
            formatted = formatted.rstrip('0').rstrip('.')
        return formatted


def format_number(value: float, decimals: int = 4) -> str:
    """
    Format a number with specified decimal places.
    
    Args:
        value: The number to format
        decimals: Number of decimal places
    
    Returns:
        Formatted string with trailing zeros removed
    """
    formatted = f"{value:.{decimals}f}"
    if '.' in formatted:
        formatted = formatted.rstrip('0').rstrip('.')
    return formatted
