from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QTextEdit, QPushButton, QCalendarWidget,
    QCheckBox, QGroupBox, QMessageBox
)
from PySide6.QtCore import QDate, Qt
from PySide6.QtGui import QFont


class TaskDialog(QDialog):
    def __init__(self, parent=None, task=None):
        super().__init__(parent)
        self.task = task
        self.is_edit_mode = task is not None
        
        self.setWindowTitle("Modifier la tâche" if self.is_edit_mode else "Nouvelle tâche")
        self.setMinimumSize(600, 700)
        
        self.setup_ui()
        
        if self.is_edit_mode:
            self.load_task_data()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Titre
        title_label = QLabel("Titre de la tâche *")
        title_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Ex: Développer la fonctionnalité X")
        layout.addWidget(title_label)
        layout.addWidget(self.title_input)
        
        # Assigné à
        assignee_label = QLabel("Assigné à")
        assignee_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        self.assignee_input = QLineEdit()
        self.assignee_input.setPlaceholderText("Ex: Jean Dupont")
        layout.addWidget(assignee_label)
        layout.addWidget(self.assignee_input)
        
        # Description
        desc_label = QLabel("Description")
        desc_label.setStyleSheet("font-weight: bold; font-size: 11pt;")
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Détails de la tâche...")
        self.description_input.setMaximumHeight(100)
        layout.addWidget(desc_label)
        layout.addWidget(self.description_input)
        
        # === Section Dates ===
        dates_group = QGroupBox("Dates de la tâche")
        dates_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                font-size: 11pt;
                border: 2px solid #e30613;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                color: #e30613;
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        dates_layout = QVBoxLayout(dates_group)
        
        # Case à cocher "Tâche sur un seul jour"
        self.same_day_checkbox = QCheckBox("📅 Tâche sur un seul jour (même date)")
        self.same_day_checkbox.setStyleSheet("font-size: 10pt; padding: 5px;")
        self.same_day_checkbox.toggled.connect(self.on_same_day_toggled)
        dates_layout.addWidget(self.same_day_checkbox)
        
        # Calendrier Date de début
        start_label = QLabel("Date de début *")
        start_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        self.start_calendar = QCalendarWidget()
        self.start_calendar.setMaximumHeight(200)
        self.start_calendar.setSelectedDate(QDate.currentDate())
        self.start_calendar.selectionChanged.connect(self.on_start_date_changed)
        dates_layout.addWidget(start_label)
        dates_layout.addWidget(self.start_calendar)
        
        # Calendrier Date de fin
        self.end_label = QLabel("Date de fin (échéance) *")
        self.end_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        self.end_calendar = QCalendarWidget()
        self.end_calendar.setMaximumHeight(200)
        self.end_calendar.setSelectedDate(QDate.currentDate())
        dates_layout.addWidget(self.end_label)
        dates_layout.addWidget(self.end_calendar)
        
        layout.addWidget(dates_group)
        
        # Label d'information durée
        self.duration_label = QLabel("")
        self.duration_label.setStyleSheet("""
            background-color: #ffe5e7;
            color: #e30613;
            padding: 8px;
            border-radius: 5px;
            font-weight: bold;
        """)
        self.duration_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.duration_label)
        self.update_duration_label()
        
        # Boutons
        buttons_layout = QHBoxLayout()
        
        self.save_button = QPushButton("💾 Enregistrer")
        self.save_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #28a745, stop:1 #218838);
                color: white;
                font-weight: bold;
                padding: 10px 20px;
                border-radius: 8px;
                min-height: 40px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #34ce57, stop:1 #28a745);
            }
        """)
        self.save_button.clicked.connect(self.accept)
        
        self.cancel_button = QPushButton("❌ Annuler")
        self.cancel_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #6c757d, stop:1 #5a6268);
                color: white;
                font-weight: bold;
                padding: 10px 20px;
                border-radius: 8px;
                min-height: 40px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #7d8a94, stop:1 #6c757d);
            }
        """)
        self.cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(self.cancel_button)
        buttons_layout.addWidget(self.save_button)
        
        layout.addLayout(buttons_layout)
        
        # Connexions pour mise à jour durée
        self.start_calendar.selectionChanged.connect(self.update_duration_label)
        self.end_calendar.selectionChanged.connect(self.update_duration_label)
    
    def on_same_day_toggled(self, checked):
        """Quand la case 'même jour' est cochée"""
        if checked:
            # Synchroniser la date de fin avec la date de début
            self.end_calendar.setSelectedDate(self.start_calendar.selectedDate())
            # Désactiver le calendrier de fin
            self.end_calendar.setEnabled(False)
            self.end_label.setStyleSheet("font-weight: bold; color: #6c757d;")
        else:
            # Réactiver le calendrier de fin
            self.end_calendar.setEnabled(True)
            self.end_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        
        self.update_duration_label()
    
    def on_start_date_changed(self):
        """Quand la date de début change"""
        if self.same_day_checkbox.isChecked():
            # Si "même jour" est coché, synchroniser
            self.end_calendar.setSelectedDate(self.start_calendar.selectedDate())
        else:
            # Sinon, s'assurer que fin >= début
            if self.end_calendar.selectedDate() < self.start_calendar.selectedDate():
                self.end_calendar.setSelectedDate(self.start_calendar.selectedDate())
    
    def update_duration_label(self):
        """Mettre à jour le label affichant la durée"""
        start_date = self.start_calendar.selectedDate()
        end_date = self.end_calendar.selectedDate()
        
        days = start_date.daysTo(end_date)
        
        if days == 0:
            self.duration_label.setText("📅 Tâche sur 1 jour")
        elif days == 1:
            self.duration_label.setText("📅 Durée : 2 jours")
        else:
            self.duration_label.setText(f"📅 Durée : {days + 1} jours")
    
    def load_task_data(self):
        """Charger les données d'une tâche existante"""
        if not self.task:
            return
        
        self.title_input.setText(self.task.title)
        self.assignee_input.setText(self.task.assignee)
        self.description_input.setPlainText(self.task.description)
        
        # Charger les dates si elles existent
        if hasattr(self.task, 'start_date') and self.task.start_date:
            start_date = QDate.fromString(self.task.start_date, "yyyy-MM-dd")
            self.start_calendar.setSelectedDate(start_date)
        
        if self.task.due_date:
            end_date = QDate.fromString(self.task.due_date, "yyyy-MM-dd")
            self.end_calendar.setSelectedDate(end_date)
        
        # Vérifier si c'est le même jour
        if hasattr(self.task, 'start_date') and self.task.start_date == self.task.due_date:
            self.same_day_checkbox.setChecked(True)
    
    def accept(self):
        """Validation avant fermeture"""
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Champ requis", "Le titre est obligatoire !")
            return
        
        # Vérifier que date de fin >= date de début
        if self.end_calendar.selectedDate() < self.start_calendar.selectedDate():
            QMessageBox.warning(
                self, 
                "Dates invalides", 
                "La date de fin doit être après ou égale à la date de début !"
            )
            return
        
        super().accept()
    
    def get_task_data(self):
        """Récupérer les données saisies"""
        return {
            'title': self.title_input.text().strip(),
            'assignee': self.assignee_input.text().strip(),
            'description': self.description_input.toPlainText(),
            'start_date': self.start_calendar.selectedDate().toString("yyyy-MM-dd"),
            'due_date': self.end_calendar.selectedDate().toString("yyyy-MM-dd")
        }
