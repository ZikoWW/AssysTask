from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QTextEdit, QPushButton, QDateEdit,
    QCheckBox, QGroupBox, QMessageBox, QFrame
)
from PySide6.QtCore import QDate, Qt
from PySide6.QtGui import QFont


class TaskDialog(QDialog):
    def __init__(self, parent=None, task=None):
        super().__init__(parent)
        self.task = task
        self.is_edit_mode = task is not None
        
        self.setWindowTitle("Modifier la tâche" if self.is_edit_mode else "Nouvelle tâche")
        self.setMinimumSize(500, 550)
        self.setMaximumSize(600, 650)
        
        self.setup_ui()
        
        if self.is_edit_mode:
            self.load_task_data()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(25, 25, 25, 25)
        
        # === Titre ===
        title_label = QLabel("📋 Titre *")
        title_label.setStyleSheet("font-weight: bold; font-size: 12pt; color: #e30613;")
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Ex: Développer la fonctionnalité X")
        self.title_input.setMinimumHeight(35)
        layout.addWidget(title_label)
        layout.addWidget(self.title_input)
        
        # === Assigné à ===
        assignee_label = QLabel("👤 Assigné à")
        assignee_label.setStyleSheet("font-weight: bold; font-size: 12pt; color: #495057;")
        self.assignee_input = QLineEdit()
        self.assignee_input.setPlaceholderText("Ex: Jean Dupont")
        self.assignee_input.setMinimumHeight(35)
        layout.addWidget(assignee_label)
        layout.addWidget(self.assignee_input)
        
        # === Description ===
        desc_label = QLabel("📝 Description")
        desc_label.setStyleSheet("font-weight: bold; font-size: 12pt; color: #495057;")
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Détails de la tâche...")
        self.description_input.setMaximumHeight(80)
        layout.addWidget(desc_label)
        layout.addWidget(self.description_input)
        
        # Ligne de séparation
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("background-color: #dee2e6;")
        layout.addWidget(line)
        
        # === DATES - Version simplifiée avec QDateEdit ===
        dates_label = QLabel("📅 Dates de la tâche")
        dates_label.setStyleSheet("""
            font-weight: bold; 
            font-size: 13pt; 
            color: #e30613;
            margin-top: 5px;
        """)
        layout.addWidget(dates_label)
        
        # Case à cocher "Même jour"
        self.same_day_checkbox = QCheckBox("Un seul jour")
        self.same_day_checkbox.setStyleSheet("""
            QCheckBox {
                font-size: 11pt;
                padding: 8px;
                spacing: 10px;
            }
            QCheckBox::indicator {
                width: 20px;
                height: 20px;
            }
        """)
        self.same_day_checkbox.toggled.connect(self.on_same_day_toggled)
        layout.addWidget(self.same_day_checkbox)
        
        # Date de début
        start_layout = QHBoxLayout()
        start_label = QLabel("Date de début *")
        start_label.setMinimumWidth(120)
        start_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setDisplayFormat("dd/MM/yyyy")
        self.start_date.setMinimumHeight(40)
        self.start_date.setStyleSheet("""
            QDateEdit {
                font-size: 11pt;
                padding: 5px 10px;
                border: 2px solid #e9ecef;
                border-radius: 6px;
            }
            QDateEdit:focus {
                border: 2px solid #e30613;
            }
        """)
        self.start_date.dateChanged.connect(self.on_start_date_changed)
        
        start_layout.addWidget(start_label)
        start_layout.addWidget(self.start_date)
        layout.addLayout(start_layout)
        
        # Date de fin
        end_layout = QHBoxLayout()
        self.end_label = QLabel("Date de fin *")
        self.end_label.setMinimumWidth(120)
        self.end_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDate(QDate.currentDate())
        self.end_date.setDisplayFormat("dd/MM/yyyy")
        self.end_date.setMinimumHeight(40)
        self.end_date.setStyleSheet("""
            QDateEdit {
                font-size: 11pt;
                padding: 5px 10px;
                border: 2px solid #e9ecef;
                border-radius: 6px;
            }
            QDateEdit:focus {
                border: 2px solid #e30613;
            }
        """)
        
        end_layout.addWidget(self.end_label)
        end_layout.addWidget(self.end_date)
        layout.addLayout(end_layout)
        
        # Label durée
        self.duration_label = QLabel("")
        self.duration_label.setStyleSheet("""
            background-color: #ffe5e7;
            color: #e30613;
            padding: 10px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 11pt;
        """)
        self.duration_label.setAlignment(Qt.AlignCenter)
        self.duration_label.setMinimumHeight(40)
        layout.addWidget(self.duration_label)
        self.update_duration_label()
        
        # Espacement
        layout.addStretch()
        
        # === Boutons ===
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        self.cancel_button = QPushButton("❌ Annuler")
        self.cancel_button.setMinimumHeight(45)
        self.cancel_button.setStyleSheet("""
            QPushButton {
                background: #6c757d;
                color: white;
                font-weight: bold;
                font-size: 11pt;
                padding: 10px 20px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #5a6268;
            }
        """)
        self.cancel_button.clicked.connect(self.reject)
        
        self.save_button = QPushButton("💾 Enregistrer")
        self.save_button.setMinimumHeight(45)
        self.save_button.setStyleSheet("""
            QPushButton {
                background: #28a745;
                color: white;
                font-weight: bold;
                font-size: 11pt;
                padding: 10px 20px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #218838;
            }
        """)
        self.save_button.clicked.connect(self.accept)
        
        buttons_layout.addWidget(self.cancel_button)
        buttons_layout.addWidget(self.save_button)
        
        layout.addLayout(buttons_layout)
        
        # Connexions
        self.start_date.dateChanged.connect(self.update_duration_label)
        self.end_date.dateChanged.connect(self.update_duration_label)
    
    def on_same_day_toggled(self, checked):
        if checked:
            self.end_date.setDate(self.start_date.date())
            self.end_date.setEnabled(False)
            self.end_label.setStyleSheet("font-weight: bold; font-size: 11pt; color: #adb5bd;")
        else:
            self.end_date.setEnabled(True)
            self.end_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        
        self.update_duration_label()
    
    def on_start_date_changed(self):
        if self.same_day_checkbox.isChecked():
            self.end_date.setDate(self.start_date.date())
        else:
            if self.end_date.date() < self.start_date.date():
                self.end_date.setDate(self.start_date.date())
    
    def update_duration_label(self):
        start = self.start_date.date()
        end = self.end_date.date()
        
        days = start.daysTo(end)
        
        if days == 0:
            self.duration_label.setText("⏱️ Tâche sur 1 jour")
        elif days == 1:
            self.duration_label.setText("⏱️ Durée : 2 jours")
        else:
            self.duration_label.setText(f"⏱️ Durée : {days + 1} jours")
    
    def load_task_data(self):
        if not self.task:
            return
        
        self.title_input.setText(self.task.title)
        self.assignee_input.setText(self.task.assignee)
        self.description_input.setPlainText(self.task.description)
        
        if hasattr(self.task, 'start_date') and self.task.start_date:
            start = QDate.fromString(self.task.start_date, "yyyy-MM-dd")
            self.start_date.setDate(start)
        
        if self.task.due_date:
            end = QDate.fromString(self.task.due_date, "yyyy-MM-dd")
            self.end_date.setDate(end)
        
        if hasattr(self.task, 'start_date') and self.task.start_date == self.task.due_date:
            self.same_day_checkbox.setChecked(True)
    
    def accept(self):
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Champ requis", "Le titre est obligatoire !")
            return
        
        if self.end_date.date() < self.start_date.date():
            QMessageBox.warning(
                self, 
                "Dates invalides", 
                "La date de fin doit être après ou égale à la date de début !"
            )
            return
        
        super().accept()
    
    def get_task_data(self):
        return {
            'title': self.title_input.text().strip(),
            'assignee': self.assignee_input.text().strip(),
            'description': self.description_input.toPlainText(),
            'start_date': self.start_date.date().toString("yyyy-MM-dd"),
            'due_date': self.end_date.date().toString("yyyy-MM-dd")
        }
