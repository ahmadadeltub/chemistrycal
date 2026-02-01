"""
Quiz Page
Chemistry practice quiz with score tracking.
"""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QButtonGroup
from PySide6.QtCore import Qt, QTimer

from ..components import BasePage, PageHeader, PrimaryButton, CardWidget, ResultArea
from core.storage import QuizDatabase
import random

class QuizPage(BasePage):
    """Quiz and practice page."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = QuizDatabase()
        self._current_questions = []
        self._current_index = 0
        self._score = 0
        self._total_questions = 10
        self._setup_ui()
    
    def _setup_ui(self):
        # Header
        header = PageHeader("Chemistry Quiz")
        header.backClicked.connect(self.go_back)
        self._layout.addWidget(header)
        
        # Start screen
        self._start_card = CardWidget()
        
        start_title = QLabel("Test Your Knowledge!")
        start_title.setAlignment(Qt.AlignCenter)
        start_title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        self._start_card.add_widget(start_title)
        
        start_desc = QLabel(f"Take a random {self._total_questions}-question quiz covering elements, formulas, and general chemistry concepts.")
        start_desc.setWordWrap(True)
        start_desc.setAlignment(Qt.AlignCenter)
        self._start_card.add_widget(start_desc)
        
        start_btn = PrimaryButton("Start Quiz")
        start_btn.clicked.connect(self._start_quiz)
        self._start_card.add_widget(start_btn)
        
        self._layout.addWidget(self._start_card)
        
        # Question screen (hidden initially)
        self._question_card = CardWidget()
        self._question_card.setVisible(False)
        
        self._progress_label = QLabel("Question 1 / 10")
        self._progress_label.setAlignment(Qt.AlignCenter)
        self._progress_label.setProperty("class", "muted")
        self._question_card.add_widget(self._progress_label)
        
        self._question_text = QLabel()
        self._question_text.setWordWrap(True)
        self._question_text.setStyleSheet("font-size: 18px; font-weight: bold; margin: 15px 0;")
        self._question_text.setAlignment(Qt.AlignCenter)
        self._question_card.add_widget(self._question_text)
        
        # Options
        self._options_layout = QVBoxLayout()
        self._option_group = QButtonGroup(self)
        self._option_radios = []
        
        for i in range(4):
            radio = QRadioButton()
            radio.setStyleSheet("font-size: 16px; padding: 10px;")
            self._options_layout.addWidget(radio)
            self._option_group.addButton(radio, i)
            self._option_radios.append(radio)
        
        self._question_card.add_layout(self._options_layout)
        
        # Feedback label
        self._feedback_label = QLabel()
        self._feedback_label.setAlignment(Qt.AlignCenter)
        self._feedback_label.setVisible(False)
        self._question_card.add_widget(self._feedback_label)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        self._submit_btn = PrimaryButton("Submit Answer")
        self._submit_btn.clicked.connect(self._submit_answer)
        btn_layout.addWidget(self._submit_btn)
        
        self._next_btn = PrimaryButton("Next Question")
        self._next_btn.clicked.connect(self._next_question)
        self._next_btn.setVisible(False)
        btn_layout.addWidget(self._next_btn)
        
        self._question_card.add_layout(btn_layout)
        
        self._layout.addWidget(self._question_card)
        
        # Results screen (hidden initially)
        self._results_card = CardWidget()
        self._results_card.setVisible(False)
        
        results_title = QLabel("Quiz Complete!")
        results_title.setAlignment(Qt.AlignCenter)
        results_title.setStyleSheet("font-size: 24px; font-weight: bold;")
        self._results_card.add_widget(results_title)
        
        self._score_label = QLabel()
        self._score_label.setAlignment(Qt.AlignCenter)
        self._score_label.setStyleSheet("font-size: 48px; color: #4cc9f0; font-weight: bold; margin: 20px 0;")
        self._results_card.add_widget(self._score_label)
        
        self._message_label = QLabel()
        self._message_label.setAlignment(Qt.AlignCenter)
        self._results_card.add_widget(self._message_label)
        
        retry_btn = PrimaryButton("Try Again")
        retry_btn.clicked.connect(self._reset_ui)
        self._results_card.add_widget(retry_btn)
        
        self._layout.addWidget(self._results_card)
        
        self._layout.addStretch()
    
    def _start_quiz(self):
        """Start a new quiz session."""
        self._current_questions = self._db.get_random(self._total_questions)
        self._current_index = 0
        self._score = 0
        
        self._start_card.setVisible(False)
        self._results_card.setVisible(False)
        self._question_card.setVisible(True)
        
        self._show_question()
    
    def _show_question(self):
        """Display current question."""
        if self._current_index >= len(self._current_questions):
            self._show_results()
            return
        
        q = self._current_questions[self._current_index]
        
        self._progress_label.setText(f"Question {self._current_index + 1} / {len(self._current_questions)}")
        self._question_text.setText(q['question'])
        
        # Reset options
        self._option_group.setExclusive(False)
        for radio in self._option_radios:
            radio.setChecked(False)
            radio.setEnabled(True)
            radio.setStyleSheet("font-size: 16px; padding: 10px;")
        self._option_group.setExclusive(True)
        
        options = q['options'].copy()
        # Shuffle presentation if desired, but they usually come shuffled or fixed order from JSON
        # Here we just display them as is
        
        for i, option in enumerate(options):
            if i < len(self._option_radios):
                self._option_radios[i].setText(option)
                self._option_radios[i].setVisible(True)
        
        # Hide unused radios
        for i in range(len(options), len(self._option_radios)):
            self._option_radios[i].setVisible(False)
        
        self._submit_btn.setVisible(True)
        self._submit_btn.setEnabled(True)
        self._next_btn.setVisible(False)
        self._feedback_label.setVisible(False)
    
    def _submit_answer(self):
        """Check selected answer."""
        selected_id = self._option_group.checkedId()
        if selected_id == -1:
            return
        
        q = self._current_questions[self._current_index]
        selected_text = self._option_radios[selected_id].text()
        correct_text = q['answer']
        
        is_correct = (selected_text == correct_text)
        
        if is_correct:
            self._score += 1
            self._feedback_label.setText("Correct! 🎉")
            self._feedback_label.setStyleSheet("color: #06d6a0; font-size: 18px; font-weight: bold; margin: 10px 0;")
        else:
            self._feedback_label.setText(f"Incorrect. The answer was {correct_text}.")
            self._feedback_label.setStyleSheet("color: #ef476f; font-size: 18px; font-weight: bold; margin: 10px 0;")
        
        self._feedback_label.setVisible(True)
        
        # Disable radios
        for radio in self._option_radios:
            radio.setEnabled(False)
        
        self._submit_btn.setVisible(False)
        self._next_btn.setVisible(True)
    
    def _next_question(self):
        """Move to next question."""
        self._current_index += 1
        self._show_question()
    
    def _show_results(self):
        """Show final score."""
        self._question_card.setVisible(False)
        self._results_card.setVisible(True)
        
        percent = (self._score / self._total_questions) * 100
        self._score_label.setText(f"{self._score} / {self._total_questions}")
        
        if percent >= 90:
            msg = "Excellent! You're a chemistry pro! 🧪"
        elif percent >= 70:
            msg = "Great job! Keep practicing! 👏"
        elif percent >= 50:
            msg = "Good effort! Review the periodic table. 📚"
        else:
            msg = "Keep studying! You'll get there. 💪"
            
        self._message_label.setText(msg)
    
    def _reset_ui(self):
        """Reset to start screen."""
        self._results_card.setVisible(False)
        self._start_card.setVisible(True)
