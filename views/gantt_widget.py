from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea
from PySide6.QtCore import Qt, QRect, QDate
from PySide6.QtGui import QPainter, QColor, QFont, QPen
from datetime import datetime, timedelta


class GanttChart(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.tasks = []
        self.start_date = None
        self.end_date = None
        self.row_height = 40
        self.day_width = 30
        self.left_margin = 200
        self.top_margin = 50
        
        self.setMinimumHeight(400)
        self.setStyleSheet("background-color: white;")
        
    def set_tasks(self, tasks):
        """Définir les tâches à afficher"""
        self.tasks = tasks
        
        if not tasks:
            self.start_date = QDate.currentDate()
            self.end_date = self.start_date.addDays(30)
            self.update()
            return
        
        # Trouver les dates min et max
        dates = []
        for task in tasks:
            if task.due_date:
                try:
                    date = QDate.fromString(task.due_date, "yyyy-MM-dd")
                    if date.isValid():
                        dates.append(date)
                except:
                    pass
        
        if dates:
            self.start_date = min(dates).addDays(-7)  # Marge de 7 jours avant
            self.end_date = max(dates).addDays(14)    # Marge de 14 jours après
        else:
            self.start_date = QDate.currentDate()
            self.end_date = self.start_date.addDays(30)
        
        # Calculer la largeur nécessaire
        days = self.start_date.daysTo(self.end_date)
        total_width = self.left_margin + (days * self.day_width) + 50
        total_height = self.top_margin + (len(tasks) * self.row_height) + 50
        
        self.setMinimumSize(total_width, total_height)
        self.update()
    
    def paintEvent(self, event):
        if not self.tasks or not self.start_date:
            return
        
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Dessiner l'en-tête des dates
        self._draw_header(painter)
        
        # Dessiner la grille
        self._draw_grid(painter)
        
        # Dessiner les tâches
        self._draw_tasks(painter)
        
        # Dessiner la ligne "aujourd'hui"
        self._draw_today_line(painter)
    
    def _draw_header(self, painter):
        """Dessiner l'en-tête avec les dates"""
        font = QFont("Poppins", 9, QFont.Bold)
        painter.setFont(font)
        
        # Fond de l'en-tête
        painter.fillRect(0, 0, self.width(), self.top_margin, QColor("#495057"))
        
        # Dates
        painter.setPen(QColor("#ffffff"))
        current_date = self.start_date
        x = self.left_margin
        
        while current_date <= self.end_date:
            # Dessiner le jour
            day_text = current_date.toString("dd")
            month_text = current_date.toString("MMM")
            
            painter.drawText(x, 15, self.day_width, 15, Qt.AlignCenter, day_text)
            
            # Dessiner le mois (seulement le 1er du mois)
            if current_date.day() == 1:
                painter.drawText(x, 32, self.day_width * 3, 15, Qt.AlignLeft, month_text.upper())
            
            # Ligne de séparation
            painter.setPen(QColor("#6c757d"))
            painter.drawLine(x, 0, x, self.top_margin)
            
            painter.setPen(QColor("#ffffff"))
            x += self.day_width
            current_date = current_date.addDays(1)
    
    def _draw_grid(self, painter):
        """Dessiner la grille de fond"""
        days = self.start_date.daysTo(self.end_date)
        
        # Lignes verticales (jours)
        painter.setPen(QPen(QColor("#e9ecef"), 1))
        for i in range(days + 1):
            x = self.left_margin + (i * self.day_width)
            painter.drawLine(x, self.top_margin, x, self.height())
        
        # Lignes horizontales (tâches)
        for i in range(len(self.tasks) + 1):
            y = self.top_margin + (i * self.row_height)
            painter.drawLine(0, y, self.width(), y)
        
        # Colorer les week-ends
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#f8f9fa"))
        current_date = self.start_date
        x = self.left_margin
        
        while current_date <= self.end_date:
            if current_date.dayOfWeek() in [6, 7]:  # Samedi ou Dimanche
                rect = QRect(x, self.top_margin, self.day_width, 
                           len(self.tasks) * self.row_height)
                painter.drawRect(rect)
            x += self.day_width
            current_date = current_date.addDays(1)
    
    def _draw_tasks(self, painter):
        """Dessiner les barres de tâches"""
        font = QFont("Poppins", 9)
        painter.setFont(font)
        
        for i, task in enumerate(self.tasks):
            y = self.top_margin + (i * self.row_height)
            
            # Nom de la tâche (colonne gauche)
            painter.setPen(QColor("#2c3e50"))
            task_name = task.title[:25] + "..." if len(task.title) > 25 else task.title
            painter.drawText(10, y + 5, self.left_margin - 20, self.row_height - 10,
                           Qt.AlignLeft | Qt.AlignVCenter, task_name)
            
            # Barre de la tâche
            if task.due_date:
                try:
                    due_date = QDate.fromString(task.due_date, "yyyy-MM-dd")
                    if due_date.isValid():
                        # Position de la barre
                        days_from_start = self.start_date.daysTo(due_date)
                        x = self.left_margin + (days_from_start * self.day_width)
                        
                        # Durée de la barre (5 jours par défaut)
                        bar_width = 5 * self.day_width
                        bar_height = self.row_height - 10
                        
                        # Couleur selon le statut
                        if task.status == "DONE":
                            color = QColor("#28a745")
                        elif due_date < QDate.currentDate():
                            color = QColor("#dc3545")  # En retard
                        elif due_date == QDate.currentDate():
                            color = QColor("#ffc107")  # Aujourd'hui
                        else:
                            color = QColor("#e30613")  # À venir
                        
                        # Dessiner la barre
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(color)
                        bar_rect = QRect(x, y + 5, bar_width, bar_height)
                        painter.drawRoundedRect(bar_rect, 4, 4)
                        
                        # Texte sur la barre
                        painter.setPen(QColor("#ffffff"))
                        assignee = task.assignee[:10] if task.assignee else "Non assigné"
                        painter.drawText(bar_rect, Qt.AlignCenter, assignee)
                        
                except:
                    pass
    
    def _draw_today_line(self, painter):
        """Dessiner une ligne pour marquer aujourd'hui"""
        today = QDate.currentDate()
        if self.start_date <= today <= self.end_date:
            days_from_start = self.start_date.daysTo(today)
            x = self.left_margin + (days_from_start * self.day_width)
            
            painter.setPen(QPen(QColor("#ff0715"), 2, Qt.DashLine))
            painter.drawLine(x, self.top_margin, x, self.height())
            
            # Étiquette "AUJOURD'HUI"
            painter.setPen(QColor("#ffffff"))
            painter.setBrush(QColor("#ff0715"))
            label_rect = QRect(x - 50, self.top_margin - 20, 100, 18)
            painter.drawRoundedRect(label_rect, 4, 4)
            painter.drawText(label_rect, Qt.AlignCenter, "AUJOURD'HUI")


class GanttWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Titre
        title_label = QLabel("📊 Diagramme de Gantt")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18pt;
                font-weight: bold;
                color: #e30613;
                padding: 15px;
                background-color: #f8f9fa;
                border-bottom: 3px solid #e30613;
            }
        """)
        layout.addWidget(title_label)
        
        # Zone de défilement pour le Gantt
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.gantt_chart = GanttChart()
        scroll.setWidget(self.gantt_chart)
        
        layout.addWidget(scroll)
        
        # Légende
        legend_layout = QHBoxLayout()
        legend_layout.setContentsMargins(20, 10, 20, 10)
        
        legends = [
            ("#28a745", "✅ Terminé"),
            ("#e30613", "📌 À venir"),
            ("#ffc107", "⚡ Aujourd'hui"),
            ("#dc3545", "⚠️ En retard"),
        ]
        
        for color, text in legends:
            color_box = QLabel()
            color_box.setFixedSize(20, 20)
            color_box.setStyleSheet(f"background-color: {color}; border-radius: 4px;")
            
            text_label = QLabel(text)
            text_label.setStyleSheet("font-weight: 600; padding-left: 5px;")
            
            legend_layout.addWidget(color_box)
            legend_layout.addWidget(text_label)
            legend_layout.addSpacing(20)
        
        legend_layout.addStretch()
        layout.addLayout(legend_layout)
    
    def refresh_gantt(self, tasks):
        """Rafraîchir le Gantt avec de nouvelles tâches"""
        self.gantt_chart.set_tasks(tasks)
