"""
Storage Module
Handles loading and saving data to JSON files.
"""

import json
import os
from typing import Dict, List, Any, Optional
from pathlib import Path


def get_data_dir() -> Path:
    """Get the data directory path."""
    # Check if running from the project directory
    current = Path(__file__).parent.parent / 'data'
    if current.exists():
        return current
    
    # Fallback to current working directory
    return Path.cwd() / 'data'


def load_json(filename: str) -> Any:
    """Load data from a JSON file."""
    filepath = get_data_dir() / filename
    if not filepath.exists():
        return None
    
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json(filename: str, data: Any) -> None:
    """Save data to a JSON file."""
    filepath = get_data_dir() / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


class ElementsDatabase:
    """Database for element data."""
    
    def __init__(self):
        self._elements: List[Dict] = []
        self._by_symbol: Dict[str, Dict] = {}
        self._by_number: Dict[int, Dict] = {}
        self._by_name: Dict[str, Dict] = {}
        self._atomic_masses: Dict[str, float] = {}
        self.load()
    
    def load(self) -> None:
        """Load elements from JSON file."""
        data = load_json('elements.json')
        if data:
            self._elements = data
            self._index_elements()
    
    def _index_elements(self) -> None:
        """Create lookup indices."""
        self._by_symbol = {}
        self._by_number = {}
        self._by_name = {}
        self._atomic_masses = {}
        
        for element in self._elements:
            symbol = element.get('symbol', '')
            number = element.get('atomic_number', 0)
            name = element.get('name', '').lower()
            mass = element.get('atomic_mass', 0)
            
            self._by_symbol[symbol] = element
            self._by_number[number] = element
            self._by_name[name] = element
            self._atomic_masses[symbol] = mass
    
    @property
    def elements(self) -> List[Dict]:
        """Get all elements."""
        return self._elements
    
    @property
    def atomic_masses(self) -> Dict[str, float]:
        """Get atomic mass lookup dictionary."""
        return self._atomic_masses
    
    @property
    def symbols(self) -> set:
        """Get set of all element symbols."""
        return set(self._by_symbol.keys())
    
    def get_by_symbol(self, symbol: str) -> Optional[Dict]:
        """Get element by symbol."""
        return self._by_symbol.get(symbol)
    
    def get_by_number(self, number: int) -> Optional[Dict]:
        """Get element by atomic number."""
        return self._by_number.get(number)
    
    def get_by_name(self, name: str) -> Optional[Dict]:
        """Get element by name (case insensitive)."""
        return self._by_name.get(name.lower())
    
    def search(self, query: str) -> List[Dict]:
        """Search elements by name, symbol, or atomic number."""
        query = query.strip().lower()
        results = []
        
        # Try atomic number first
        try:
            number = int(query)
            element = self.get_by_number(number)
            if element:
                return [element]
        except ValueError:
            pass
        
        # Search by symbol or name
        for element in self._elements:
            symbol = element.get('symbol', '').lower()
            name = element.get('name', '').lower()
            
            if query == symbol or query == name:
                return [element]  # Exact match
            
            if query in symbol or query in name:
                results.append(element)
        
        return results
    
    def get_by_category(self, category: str) -> List[Dict]:
        """Get all elements in a category."""
        return [e for e in self._elements 
                if e.get('category', '').lower() == category.lower()]
    
    def get_categories(self) -> List[str]:
        """Get list of all categories."""
        categories = set()
        for element in self._elements:
            cat = element.get('category')
            if cat:
                categories.add(cat)
        return sorted(categories)


class QuizDatabase:
    """Database for quiz questions."""
    
    def __init__(self):
        self._questions: List[Dict] = []
        self.load()
    
    def load(self) -> None:
        """Load questions from JSON file."""
        data = load_json('quizzes.json')
        if data:
            self._questions = data
    
    @property
    def questions(self) -> List[Dict]:
        """Get all questions."""
        return self._questions
    
    def get_random(self, count: int = 10) -> List[Dict]:
        """Get random questions."""
        import random
        if count >= len(self._questions):
            return self._questions.copy()
        return random.sample(self._questions, count)
    
    def get_by_type(self, question_type: str) -> List[Dict]:
        """Get questions of a specific type."""
        return [q for q in self._questions if q.get('type') == question_type]


class HistoryManager:
    """Manager for calculation history."""
    
    FILENAME = 'history.json'
    MAX_ENTRIES = 100
    
    def __init__(self):
        self._history: List[Dict] = []
        self.load()
    
    def load(self) -> None:
        """Load history from file."""
        data = load_json(self.FILENAME)
        if data and isinstance(data, list):
            self._history = data
    
    def save(self) -> None:
        """Save history to file."""
        save_json(self.FILENAME, self._history)
    
    @property
    def history(self) -> List[Dict]:
        """Get all history entries."""
        return self._history
    
    def add(self, entry: Dict) -> None:
        """Add a history entry."""
        from datetime import datetime
        entry['timestamp'] = datetime.now().isoformat()
        self._history.insert(0, entry)
        
        # Trim to max entries
        if len(self._history) > self.MAX_ENTRIES:
            self._history = self._history[:self.MAX_ENTRIES]
        
        self.save()
    
    def clear(self) -> None:
        """Clear all history."""
        self._history = []
        self.save()


class FavoritesManager:
    """Manager for favorite elements."""
    
    FILENAME = 'favorites.json'
    
    def __init__(self):
        self._favorites: List[str] = []
        self.load()
    
    def load(self) -> None:
        """Load favorites from file."""
        data = load_json(self.FILENAME)
        if data and isinstance(data, list):
            self._favorites = data
    
    def save(self) -> None:
        """Save favorites to file."""
        save_json(self.FILENAME, self._favorites)
    
    @property
    def favorites(self) -> List[str]:
        """Get list of favorite element symbols."""
        return self._favorites
    
    def is_favorite(self, symbol: str) -> bool:
        """Check if element is a favorite."""
        return symbol in self._favorites
    
    def add(self, symbol: str) -> None:
        """Add element to favorites."""
        if symbol not in self._favorites:
            self._favorites.append(symbol)
            self.save()
    
    def remove(self, symbol: str) -> None:
        """Remove element from favorites."""
        if symbol in self._favorites:
            self._favorites.remove(symbol)
            self.save()
    
    def toggle(self, symbol: str) -> bool:
        """Toggle favorite status. Returns new status."""
        if symbol in self._favorites:
            self.remove(symbol)
            return False
        else:
            self.add(symbol)
            return True
    
    def clear(self) -> None:
        """Clear all favorites."""
        self._favorites = []
        self.save()


class SettingsManager:
    """Manager for application settings."""
    
    FILENAME = 'settings.json'
    
    DEFAULTS = {
        'theme': 'dark',
        'font_size': 'medium',
        'show_welcome': True,
    }
    
    def __init__(self):
        self._settings: Dict = self.DEFAULTS.copy()
        self.load()
    
    def load(self) -> None:
        """Load settings from file."""
        data = load_json(self.FILENAME)
        if data and isinstance(data, dict):
            self._settings.update(data)
    
    def save(self) -> None:
        """Save settings to file."""
        save_json(self.FILENAME, self._settings)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a setting value."""
        return self._settings.get(key, default if default is not None else self.DEFAULTS.get(key))
    
    def set(self, key: str, value: Any) -> None:
        """Set a setting value."""
        self._settings[key] = value
        self.save()
    
    def reset(self) -> None:
        """Reset to default settings."""
        self._settings = self.DEFAULTS.copy()
        self.save()
