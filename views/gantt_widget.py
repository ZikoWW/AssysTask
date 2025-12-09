from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea
from PySide6.QtCore import Qt, QRect, QDate
from PySide6.QtGui import QPainter, QColor, QPen, QFont, QBrush
from datetime import datetime, timedelta


class GanttWidget(QWidget):
    def __init__(self, task_repo, parent=None):
        super().__init__(parent)
        self.task_repo = task_repo
        self.tasks = []
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Zone de défilement
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        
        # Widget de dessin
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
        self.refresh()
        
    def refresh(self):
        self.tasks = self.task_repo.get_all_tasks()
        self.calculate_dates()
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
                if task.due_date:
                    date = datetime.strptime(task.due_date, "%Y-%m-%d")
                    dates.append(date)
            except:
                pass
                
        if dates:
            self.start_date = min(dates) - timedelta(days=7)
            self.end_date = max(dates) + timedelta(days=7)
        else:
            today = datetime.now()
            self.start_date = today
            self.end_date = today + timedelta(days=30)
            
    def paintEvent(self, event):
        if not self.tasks:
            painter = QPainter(self)
            painter.drawText(self.rect(), Qt.AlignCenter, "Aucune tâche à afficher")
            return
            
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Dimensions
        margin_left = 250
        margin_top = 150  # Augmenté pour laisser de la place au titre
        row_height = 40
        day_width = 30
        
        # Calculer le nombre de jours
        total_days = (self.end_date - self.start_date).days
        
        # Redimensionner le widget si nécessaire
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
        painter.drawText(20, 85, f"Nombre de tâches : {len(self.tasks)}")
        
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
                    # Dessiner le mois précédent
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
            
            # Couleur de fond pour aujourd'hui
            if current_date.date() == datetime.now().date():
                painter.fillRect(x_pos, margin_top - 30, day_width, 30, QColor("#ffe5e7"))
            
            painter.setPen(QColor("#6c757d"))
            painter.drawText(QRect(x_pos, margin_top - 30, day_width, 30), 
                           Qt.AlignCenter, day)
            
            # Ligne verticale
            painter.setPen(QPen(QColor("#e9ecef"), 1))
            painter.drawLine(x_pos, margin_top, x_pos, margin_top + len(self.tasks) * row_height)
            
            current_date += timedelta(days=1)
            x_pos += day_width
        
        # Ligne horizontale de séparation header/contenu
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
            
            # Tronquer le texte si trop long
            task_text = task.title if len(task.title) <= 30 else task.title[:27] + "..."
            painter.drawText(text_rect, Qt.AlignVCenter | Qt.AlignLeft, task_text)
            
            # Ligne de séparation
            painter.setPen(QPen(QColor("#dee2e6"), 1))
            painter.drawLine(0, y_pos + row_height, self.width(), y_pos + row_height)
            
            # Barre de la tâche avec VRAIES dates
            if task.due_date:
                try:
                    # Utiliser start_date si disponible, sinon 7 jours avant
                    if hasattr(task, 'start_date') and task.start_date:
                        start_task = datetime.strptime(task.start_date, "%Y-%m-%d")
                    else:
                        due_date = datetime.strptime(task.due_date, "%Y-%m-%d")
                        start_task = due_date - timedelta(days=7)
                    
                    end_task = datetime.strptime(task.due_date, "%Y-%m-%d")
                    
                    # Calculer la durée réelle
                    duration_days = (end_task - start_task).days
                    
                    days_from_start = (start_task - self.start_date).days
                    task_x = margin_left + (days_from_start * day_width)
                    task_width = max(duration_days * day_width, day_width)  # Min 1 jour
                    
                    # Couleur selon le statut
                    if task.status == "DONE":
                        color = QColor("#28a745")
                    elif end_task < datetime.now():
                        color = QColor("#dc3545")
                    else:
                        color = QColor("#e30613")
                    
                    # Dessiner la barre
                    painter.fillRect(task_x, y_pos + 8, task_width, row_height - 16, color)
                    
                    # Bordure
                    painter.setPen(QPen(color.darker(120), 2))
                    painter.drawRect(task_x, y_pos + 8, task_width, row_height - 16)
                    
                    # Assigné à
                    if task.assignee:
                        painter.setPen(QColor("#ffffff"))
                        assignee_text = task.assignee if len(task.assignee) <= 10 else task.assignee[:8] + ".."
                        painter.drawText(QRect(task_x, y_pos + 8, task_width, row_height - 16),
                                       Qt.AlignCenter, assignee_text)
                    
                except Exception as e:
                    pass
            
            y_pos += row_height
        
        # Légende (en bas, après toutes les tâches)
        legend_y = margin_top + len(self.tasks) * row_height + 30
        legend_font = QFont("Poppins", 10, QFont.Bold)
        painter.setFont(legend_font)
        
        painter.setPen(QColor("#495057"))
        painter.drawText(20, legend_y, "Légende :")
        
        legend_font_normal = QFont("Poppins", 9)
        painter.setFont(legend_font_normal)
        
        # Carré rouge - En cours
        painter.fillRect(20, legend_y + 10, 20, 15, QColor("#e30613"))
        painter.setPen(QColor("#495057"))
        painter.drawText(50, legend_y + 22, "En cours")
        
        # Carré vert - Terminé
        painter.fillRect(150, legend_y + 10, 20, 15, QColor("#28a745"))
        painter.drawText(180, legend_y + 22, "Terminé")
        
        # Carré rouge foncé - En retard
        painter.fillRect(280, legend_y + 10, 20, 15, QColor("#dc3545"))
        painter.drawText(310, legend_y + 22, "En retard")
