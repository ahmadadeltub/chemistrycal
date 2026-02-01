"""
Chemical Calculations Module
Provides calculation functions for chemistry problems.
"""

import math
from typing import Dict, Tuple, List, Optional

# Constants
AVOGADRO = 6.02214076e23
GAS_CONSTANT = 8.314  # J/(mol·K)
GAS_CONSTANT_ATM = 0.0821  # L·atm/(mol·K)


def calculate_molar_mass(element_counts: Dict[str, float], 
                         atomic_masses: Dict[str, float]) -> Tuple[float, List[Tuple[str, float, float, float]]]:
    """
    Calculate molar mass from element counts.
    
    Args:
        element_counts: Dictionary of element symbols to counts
        atomic_masses: Dictionary of element symbols to atomic masses
    
    Returns:
        Tuple of (total_molar_mass, breakdown_list)
        breakdown_list contains tuples of (element, count, atomic_mass, contribution)
    """
    breakdown = []
    total = 0.0
    
    for element, count in element_counts.items():
        if element not in atomic_masses:
            raise ValueError(f"Unknown element: {element}")
        
        mass = atomic_masses[element]
        contribution = count * mass
        breakdown.append((element, count, mass, contribution))
        total += contribution
    
    return total, breakdown


def calculate_percent_composition(element_counts: Dict[str, float],
                                   atomic_masses: Dict[str, float]) -> List[Tuple[str, float, float]]:
    """
    Calculate percent composition by mass.
    
    Args:
        element_counts: Dictionary of element symbols to counts
        atomic_masses: Dictionary of element symbols to atomic masses
    
    Returns:
        List of tuples (element, mass_contribution, percent)
    """
    total_mass, breakdown = calculate_molar_mass(element_counts, atomic_masses)
    
    result = []
    for element, count, atomic_mass, contribution in breakdown:
        percent = (contribution / total_mass) * 100
        result.append((element, contribution, percent))
    
    return result


def moles_to_mass(moles: float, molar_mass: float) -> float:
    """Convert moles to mass in grams."""
    return moles * molar_mass


def mass_to_moles(mass: float, molar_mass: float) -> float:
    """Convert mass in grams to moles."""
    if molar_mass <= 0:
        raise ValueError("Molar mass must be positive")
    return mass / molar_mass


def moles_to_particles(moles: float) -> float:
    """Convert moles to number of particles."""
    return moles * AVOGADRO


def particles_to_moles(particles: float) -> float:
    """Convert number of particles to moles."""
    return particles / AVOGADRO


def mass_to_particles(mass: float, molar_mass: float) -> float:
    """Convert mass to number of particles."""
    moles = mass_to_moles(mass, molar_mass)
    return moles_to_particles(moles)


def particles_to_mass(particles: float, molar_mass: float) -> float:
    """Convert number of particles to mass."""
    moles = particles_to_moles(particles)
    return moles_to_mass(moles, molar_mass)


# Solution calculations

def calculate_molarity(moles: float, liters: float) -> float:
    """Calculate molarity (M = mol/L)."""
    if liters <= 0:
        raise ValueError("Volume must be positive")
    return moles / liters


def calculate_moles_from_molarity(molarity: float, liters: float) -> float:
    """Calculate moles from molarity and volume."""
    return molarity * liters


def calculate_volume_from_molarity(moles: float, molarity: float) -> float:
    """Calculate volume in liters from moles and molarity."""
    if molarity <= 0:
        raise ValueError("Molarity must be positive")
    return moles / molarity


def dilution_equation(m1: float = None, v1: float = None, 
                      m2: float = None, v2: float = None) -> Tuple[str, float]:
    """
    Solve M1V1 = M2V2 for the unknown variable.
    Pass None for the unknown variable.
    
    Returns:
        Tuple of (variable_name, calculated_value)
    """
    values = {'M1': m1, 'V1': v1, 'M2': m2, 'V2': v2}
    unknowns = [k for k, v in values.items() if v is None]
    
    if len(unknowns) != 1:
        raise ValueError("Exactly one variable must be unknown (None)")
    
    unknown = unknowns[0]
    
    if unknown == 'M1':
        if v1 is None or v1 <= 0:
            raise ValueError("V1 must be positive")
        result = (m2 * v2) / v1
    elif unknown == 'V1':
        if m1 is None or m1 <= 0:
            raise ValueError("M1 must be positive")
        result = (m2 * v2) / m1
    elif unknown == 'M2':
        if v2 is None or v2 <= 0:
            raise ValueError("V2 must be positive")
        result = (m1 * v1) / v2
    elif unknown == 'V2':
        if m2 is None or m2 <= 0:
            raise ValueError("M2 must be positive")
        result = (m1 * v1) / m2
    
    return unknown, result


# Gas law calculations

def boyles_law(p1: float = None, v1: float = None,
               p2: float = None, v2: float = None) -> Tuple[str, float]:
    """
    Solve Boyle's Law: P1V1 = P2V2
    Pass None for the unknown variable.
    """
    values = {'P1': p1, 'V1': v1, 'P2': p2, 'V2': v2}
    unknowns = [k for k, v in values.items() if v is None]
    
    if len(unknowns) != 1:
        raise ValueError("Exactly one variable must be unknown")
    
    unknown = unknowns[0]
    
    if unknown == 'P1':
        result = (p2 * v2) / v1
    elif unknown == 'V1':
        result = (p2 * v2) / p1
    elif unknown == 'P2':
        result = (p1 * v1) / v2
    elif unknown == 'V2':
        result = (p1 * v1) / p2
    
    return unknown, result


def charles_law(v1: float = None, t1: float = None,
                v2: float = None, t2: float = None) -> Tuple[str, float]:
    """
    Solve Charles's Law: V1/T1 = V2/T2
    Temperatures must be in Kelvin.
    Pass None for the unknown variable.
    """
    values = {'V1': v1, 'T1': t1, 'V2': v2, 'T2': t2}
    unknowns = [k for k, v in values.items() if v is None]
    
    if len(unknowns) != 1:
        raise ValueError("Exactly one variable must be unknown")
    
    unknown = unknowns[0]
    
    if unknown == 'V1':
        result = (v2 * t1) / t2
    elif unknown == 'T1':
        result = (v1 * t2) / v2
    elif unknown == 'V2':
        result = (v1 * t2) / t1
    elif unknown == 'T2':
        result = (v2 * t1) / v1
    
    return unknown, result


def gay_lussacs_law(p1: float = None, t1: float = None,
                    p2: float = None, t2: float = None) -> Tuple[str, float]:
    """
    Solve Gay-Lussac's Law: P1/T1 = P2/T2
    Temperatures must be in Kelvin.
    Pass None for the unknown variable.
    """
    values = {'P1': p1, 'T1': t1, 'P2': p2, 'T2': t2}
    unknowns = [k for k, v in values.items() if v is None]
    
    if len(unknowns) != 1:
        raise ValueError("Exactly one variable must be unknown")
    
    unknown = unknowns[0]
    
    if unknown == 'P1':
        result = (p2 * t1) / t2
    elif unknown == 'T1':
        result = (p1 * t2) / p2
    elif unknown == 'P2':
        result = (p1 * t2) / t1
    elif unknown == 'T2':
        result = (p2 * t1) / p1
    
    return unknown, result


def combined_gas_law(p1: float = None, v1: float = None, t1: float = None,
                     p2: float = None, v2: float = None, t2: float = None) -> Tuple[str, float]:
    """
    Solve Combined Gas Law: (P1V1)/T1 = (P2V2)/T2
    Temperatures must be in Kelvin.
    Pass None for the unknown variable.
    """
    values = {'P1': p1, 'V1': v1, 'T1': t1, 'P2': p2, 'V2': v2, 'T2': t2}
    unknowns = [k for k, v in values.items() if v is None]
    
    if len(unknowns) != 1:
        raise ValueError("Exactly one variable must be unknown")
    
    unknown = unknowns[0]
    
    # (P1V1)/T1 = (P2V2)/T2
    if unknown == 'P1':
        result = (p2 * v2 * t1) / (v1 * t2)
    elif unknown == 'V1':
        result = (p2 * v2 * t1) / (p1 * t2)
    elif unknown == 'T1':
        result = (p1 * v1 * t2) / (p2 * v2)
    elif unknown == 'P2':
        result = (p1 * v1 * t2) / (v2 * t1)
    elif unknown == 'V2':
        result = (p1 * v1 * t2) / (p2 * t1)
    elif unknown == 'T2':
        result = (p2 * v2 * t1) / (p1 * v1)
    
    return unknown, result


# pH calculations

def calculate_ph(h_concentration: float) -> float:
    """Calculate pH from H+ concentration."""
    if h_concentration <= 0:
        raise ValueError("H+ concentration must be positive")
    return -math.log10(h_concentration)


def calculate_poh(oh_concentration: float) -> float:
    """Calculate pOH from OH- concentration."""
    if oh_concentration <= 0:
        raise ValueError("OH- concentration must be positive")
    return -math.log10(oh_concentration)


def ph_to_h_concentration(ph: float) -> float:
    """Calculate H+ concentration from pH."""
    return 10 ** (-ph)


def poh_to_oh_concentration(poh: float) -> float:
    """Calculate OH- concentration from pOH."""
    return 10 ** (-poh)


def ph_to_poh(ph: float) -> float:
    """Convert pH to pOH (at 25°C, pH + pOH = 14)."""
    return 14 - ph


def poh_to_ph(poh: float) -> float:
    """Convert pOH to pH (at 25°C, pH + pOH = 14)."""
    return 14 - poh


# Unit conversions

def celsius_to_kelvin(celsius: float) -> float:
    """Convert Celsius to Kelvin."""
    return celsius + 273.15


def kelvin_to_celsius(kelvin: float) -> float:
    """Convert Kelvin to Celsius."""
    return kelvin - 273.15


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9


def fahrenheit_to_kelvin(fahrenheit: float) -> float:
    """Convert Fahrenheit to Kelvin."""
    return celsius_to_kelvin(fahrenheit_to_celsius(fahrenheit))


def kelvin_to_fahrenheit(kelvin: float) -> float:
    """Convert Kelvin to Fahrenheit."""
    return celsius_to_fahrenheit(kelvin_to_celsius(kelvin))


def atm_to_kpa(atm: float) -> float:
    """Convert atmospheres to kilopascals."""
    return atm * 101.325


def kpa_to_atm(kpa: float) -> float:
    """Convert kilopascals to atmospheres."""
    return kpa / 101.325


def atm_to_mmhg(atm: float) -> float:
    """Convert atmospheres to mmHg."""
    return atm * 760


def mmhg_to_atm(mmhg: float) -> float:
    """Convert mmHg to atmospheres."""
    return mmhg / 760


def kpa_to_mmhg(kpa: float) -> float:
    """Convert kilopascals to mmHg."""
    return kpa * 7.50062


def mmhg_to_kpa(mmhg: float) -> float:
    """Convert mmHg to kilopascals."""
    return mmhg / 7.50062


def liters_to_ml(liters: float) -> float:
    """Convert liters to milliliters."""
    return liters * 1000


def ml_to_liters(ml: float) -> float:
    """Convert milliliters to liters."""
    return ml / 1000


def grams_to_kg(grams: float) -> float:
    """Convert grams to kilograms."""
    return grams / 1000


def kg_to_grams(kg: float) -> float:
    """Convert kilograms to grams."""
    return kg * 1000
