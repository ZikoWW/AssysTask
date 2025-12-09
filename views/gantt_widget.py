from PySide6.QtWidgets import QWidget, QVBoxLayout, QScrollArea, QMessageBox, QDialog, QVBoxLayout as QVBoxLayoutDialog, QLabel, QPushButton, QTextEdit
from PySide6.QtCore import Qt, QRect, QDate, QPoint
from PySide6.QtGui import QPainter, QColor, QPen, QFont, QBrush, QCursor
from datetime import datetime, timedelta


class TaskInfoDialog(QDialog):
    """Fenêtre d'information détaillée d'une tâche"""
    def __init__(self, task, parent=None):
        super().__init__(parent)
        self.task = task
        self.setWindowTitle(f"Détails : {task.title}")
        self.setMinimumSize(500, 400)
        
        layout = QVBoxLayoutDialog(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Titre
        title_label = QLabel(f"📋 {task.title}")
        title_label.setStyleSheet("""
            font-size: 16pt;
            font-weight: bold;
            color: #e30613;
            padding: 10px;
        """)
        layout.addWidget(title_label)
        
        # Informations
        info_html = f"""
        <style>
            .label {{ color: #6c757d; font-weight: bold; }}
            .value {{ color: #2c3e50; }}
        </style>
        <p><span class="label">👤 Assigné à :</span> <span class="value">{task.assignee or 'Non assigné'}</span></p>
        <p><span class="label">📅 Début :</span> <span class="value">{task.start_date}</span></p>
        <p><span class="label">🎯 Échéance :</span> <span class="value">{task.due_date}</span></p>
        <p><span class="label">⏱️ Durée :</span> <span class="value">{self.calculate_duration()} jours</span></p>
        <p><span class="label">📊 Statut :</span> <span class="value">{self.get_status_text()}</span></p>
        """
        
        info_label = QLabel(info_html)
        info_label.setWordWrap(True)
        info_label.setStyleSheet("font-size: 11pt; padding: 10px; background-color: #f8f9fa; border-radius: 8px;")
        layout.addWidget(info_label)
        
        # Description
        desc_label = QLabel("📝 Description :")
        desc_label.setStyleSheet("font-weight: bold; font-size: 12pt; color: #495057; margin-top: 10px;")
        layout.addWidget(desc_label)
        
        desc_text = QTextEdit()
        desc_text.setPlainText(task.description or "Aucune description")
        desc_text.setReadOnly(True)
        desc_text.setStyleSheet("""
            background-color: white;
            border: 2px solid #e9ecef;
            border-radius: 8px;
            padding: 10px;
            font-size: 10pt;
        """)
        layout.addWidget(desc_text)
        
        # Bouton fermer
        close_btn = QPushButton("✓ Fermer")
        close_btn.setStyleSheet("""
            QPushButton {
                background: #6c757d;
                color: white;
                font-weight: bold;
                padding: 10px 20px;
                border-radius: 6px;
                font-size: 11pt;
            }
            QPushButton:hover {
                background: #5a6268;
            }
        """)
        close_btn.setMinimumHeight(40)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
    
    def calculate_duration(self):
        try:
            start = datetime.strptime(self.task.start_date, "%Y-%m-%d")
            end = datetime.strptime(self.task.due_date, "%Y-%m-%d")
            return (end - start).days + 1
        except:
            return 0
    
    def get_status_text(self):
        status_map = {
            "TODO": "🔴 À faire",
            "DONE": "✅ Terminé",
            "IN_PROGRESS": "🔄 En cours"
        }
        return status_map.get(self.task.status, self.task.status)


class GanttWidget(QWidget):
    def __init__(self, task_repo, parent=None):
        super().__init__(parent)
        self.task_repo = task_repo
        self.tasks = []
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        
        self.canvas = GanttCanvas(self.task_repo)
        scroll.setWidget(self.canvas)
        
        layout.addWidget(scroll)
        
    def refresh(self):
        self.canvas.refresh()


class GanttCanvas(QWidget):
    def __init__(self, task_repo, parent=None):
        super().__init__(parent)
        self.task_repo = task_repo
        self.tasks = []
        self.start_date = None
        self.end_date = None
        self.setMinimumSize(1200, 600)
        self.task_rects = []  # Liste pour stocker les rectangles des tâches
        self.refresh()
        
        # Activer le suivi de la souris
        self.setMouseTracking(True)
        
    def refresh(self):
        self.tasks = self.task_repo.get_all_tasks()
        self.calculate_dates()
        self.task_rects = []
        self.update()
        
    def calculate_dates(self):
        if not self.tasks:
            today = datetime.now()
            self.start_date = today
            self.end_date = today + timedelta(days=30)
            return
            
        dates = []
        for task in self.tasks:
            try:
                if hasattr(task, 'start_date') and task.start_date:
                    dates.append(datetime.strptime(task.start_date, "%Y-%m-%d"))
                if task.due_date:
                    dates.append(datetime.strptime(task.due_date, "%Y-%m-%d"))
            except:
                pass
                
        if dates:
            self.start_date = min(dates) - timedelta(days=7)
            self.end_date = max(dates) + timedelta(days=7)
        else:
            today = datetime.now()
            self.start_date = today
            self.end_date = today + timedelta(days=30)
    
    def mouseDoubleClickEvent(self, event):
        """Gestion du double-clic sur une barre de tâche"""
        pos = event.pos()
        
        # Vérifier si on a cliqué sur une barre
        for rect, task in self.task_rects:
            if rect.contains(pos):
                dialog = TaskInfoDialog(task, self)
                dialog.exec()
                return
    
    def mouseMoveEvent(self, event):
        """Changer le curseur quand on survole une barre"""
        pos = event.pos()
        
        for rect, task in self.task_rects:
            if rect.contains(pos):
                self.setCursor(QCursor(Qt.PointingHandCursor))
                return
        
        self.setCursor(QCursor(Qt.ArrowCursor))
            
    def paintEvent(self, event):
        if not self.tasks:
            painter = QPainter(self)
            painter.drawText(self.rect(), Qt.AlignCenter, "Aucune tâche à afficher")
            return
            
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Réinitialiser la liste des rectangles cliquables
        self.task_rects = []
        
        # Dimensions
        margin_left = 250
        margin_top = 150
        row_height = 40
        day_width = 30
        
        total_days = (self.end_date - self.start_date).days
        
        min_width = margin_left + (total_days * day_width) + 50
        min_height = margin_top + (len(self.tasks) * row_height) + 100
        self.setMinimumSize(min_width, min_height)
        
        # Dessiner le titre en haut à gauche
        title_font = QFont("Poppins", 18, QFont.Bold)
        painter.setFont(title_font)
        painter.setPen(QColor("#e30613"))
        painter.drawText(20, 40, "Diagramme de Gantt - Vue chronologique")
        
        # Sous-titre
        subtitle_font = QFont("Poppins", 10)
        painter.setFont(subtitle_font)
        painter.setPen(QColor("#6c757d"))
        painter.drawText(20, 65, f"Période : {self.start_date.strftime('%d/%m/%Y')} - {self.end_date.strftime('%d/%m/%Y')}")
        painter.drawText(20, 85, f"Nombre de tâches : {len(self.tasks)} | 💡 Double-cliquez sur une barre pour voir les détails")
        
        # Dessiner l'en-tête des mois
        header_font = QFont("Poppins", 10, QFont.Bold)
        painter.setFont(header_font)
        
        current_date = self.start_date
        x_pos = margin_left
        current_month = None
        month_start_x = margin_left
        
        while current_date <= self.end_date:
            month = current_date.strftime("%B %Y")
            
            if month != current_month:
                if current_month is not None:
                    month_width = x_pos - month_start_x
                    painter.setPen(QPen(QColor("#dee2e6"), 2))
                    painter.drawRect(month_start_x, margin_top - 60, month_width, 30)
                    painter.setPen(QColor("#495057"))
                    painter.drawText(QRect(month_start_x, margin_top - 60, month_width, 30), 
                                   Qt.AlignCenter, current_month)
                
                current_month = month
                month_start_x = x_pos
                
            current_date += timedelta(days=1)
            x_pos += day_width
            
        # Dessiner le dernier mois
        if current_month:
            month_width = x_pos - month_start_x
            painter.setPen(QPen(QColor("#dee2e6"), 2))
            painter.drawRect(month_start_x, margin_top - 60, month_width, 30)
            painter.setPen(QColor("#495057"))
            painter.drawText(QRect(month_start_x, margin_top - 60, month_width, 30), 
                           Qt.AlignCenter, current_month)
        
        # Dessiner l'en-tête des jours
        day_font = QFont("Poppins", 8)
        painter.setFont(day_font)
        
        current_date = self.start_date
        x_pos = margin_left
        
        while current_date <= self.end_date:
            day = current_date.strftime("%d")
            
            if current_date.date() == datetime.now().date():
                painter.fillRect(x_pos, margin_top - 30, day_width, 30, QColor("#ffe5e7"))
            
            painter.setPen(QColor("#6c757d"))
            painter.drawText(QRect(x_pos, margin_top - 30, day_width, 30), 
                           Qt.AlignCenter, day)
            
            painter.setPen(QPen(QColor("#e9ecef"), 1))
            painter.drawLine(x_pos, margin_top, x_pos, margin_top + len(self.tasks) * row_height)
            
            current_date += timedelta(days=1)
            x_pos += day_width
        
        # Ligne horizontale de séparation
        painter.setPen(QPen(QColor("#dee2e6"), 2))
        painter.drawLine(0, margin_top, self.width(), margin_top)
        
        # Dessiner les tâches
        task_font = QFont("Poppins", 9)
        painter.setFont(task_font)
        
        y_pos = margin_top
        
        for task in self.tasks:
            # Nom de la tâche (colonne de gauche)
            painter.setPen(QColor("#2c3e50"))
            text_rect = QRect(10, y_pos, margin_left - 20, row_height)
            
            task_text = task.title if len(task.title) <= 30 else task.title[:27] + "..."
            painter.drawText(text_rect, Qt.AlignVCenter | Qt.AlignLeft, task_text)
            
            # Ligne de séparation
            painter.setPen(QPen(QColor("#dee2e6"), 1))
            painter.drawLine(0, y_pos + row_height, self.width(), y_pos + row_height)
            
            # Barre de la tâche
            if task.due_date:
                try:
                    if hasattr(task, 'start_date') and task.start_date:
                        start_task = datetime.strptime(task.start_date, "%Y-%m-%d")
                    else:
                        due_date = datetime.strptime(task.due_date, "%Y-%m-%d")
                        start_task = due_date - timedelta(days=7)
                    
                    end_task = datetime.strptime(task.due_date, "%Y-%m-%d")
                    
                    # Calculer la durée réelle
                    duration_days = (end_task - start_task).days + 1
                    
                    days_from_start = (start_task - self.start_date).days
                    task_x = margin_left + (days_from_start * day_width)
                    task_width = max((duration_days - 1) * day_width, day_width)
                    
                    # Couleur selon le statut
                    if task.status == "DONE":
                        color = QColor("#28a745")
                    elif end_task < datetime.now():
                        color = QColor("#dc3545")
                    else:
                        color = QColor("#e30613")
                    
                    # Dessiner la barre
                    bar_rect = QRect(task_x, y_pos + 8, task_width, row_height - 16)
                    painter.fillRect(bar_rect, color)
                    
                    # Bordure
                    painter.setPen(QPen(color.darker(120), 2))
                    painter.drawRect(bar_rect)
                    
                    # Afficher la DURÉE au lieu du nom
                    painter.setPen(QColor("#ffffff"))
                    duration_font = QFont("Poppins", 9, QFont.Bold)
                    painter.setFont(duration_font)
                    
                    duration_text = f"{duration_days}j"
                    if duration_days == 1:
                        duration_text = "1j"
                    
                    painter.drawText(bar_rect, Qt.AlignCenter, duration_text)
                    
                    # Enregistrer le rectangle pour la détection de clic
                    self.task_rects.append((bar_rect, task))
                    
                    # Remettre la police normale
                    painter.setFont(task_font)
                    
                except Exception as e:
                    pass
            
            y_pos += row_height
        
        # Légende
        legend_y = margin_top + len(self.tasks) * row_height + 30
        legend_font = QFont("Poppins", 10, QFont.Bold)
        painter.setFont(legend_font)
        
        painter.setPen(QColor("#495057"))
        painter.drawText(20, legend_y, "Légende :")
        
        legend_font_normal = QFont("Poppins", 9)
        painter.setFont(legend_font_normal)
        
        painter.fillRect(20, legend_y + 10, 20, 15, QColor("#e30613"))
        painter.setPen(QColor("#495057"))
        painter.drawText(50, legend_y + 22, "En cours")
        
        painter.fillRect(150, legend_y + 10, 20, 15, QColor("#28a745"))
        painter.drawText(180, legend_y + 22, "Terminé")
        
        painter.fillRect(280, legend_y + 10, 20, 15, QColor("#dc3545"))
        painter.drawText(310, legend_y + 22, "En retard")
        
        painter.fillRect(410, legend_y + 10, 20, 15, QColor("#6c757d"))
        painter.drawText(440, legend_y + 22, "Durée affichée en jours (ex: 5j = 5 jours)")
