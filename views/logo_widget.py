from PySide6.QtWidgets import QLabel
from PySide6.QtGui import QPixmap, QPainter
from PySide6.QtCore import Qt, QSize


class LogoLabel(QLabel):
    """Widget personnalisé pour afficher le logo avec un rendu optimal"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._pixmap = None
        self.setMinimumSize(QSize(280, 120))
        self.setMaximumSize(QSize(280, 120))
        
    def setPixmap(self, pixmap):
        """Redimensionner le pixmap avec la meilleure qualité"""
        if pixmap and not pixmap.isNull():
            # Redimensionner avec antialiasing et qualité maximale
            self._pixmap = pixmap.scaled(
                260, 100,  # Taille légèrement plus petite que le label
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.update()
    
    def paintEvent(self, event):
        """Dessiner le logo centré avec la meilleure qualité"""
        if self._pixmap:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.Antialiasing)
            painter.setRenderHint(QPainter.SmoothPixmapTransform)
            
            # Centrer le pixmap
            x = (self.width() - self._pixmap.width()) // 2
            y = (self.height() - self._pixmap.height()) // 2
            
            painter.drawPixmap(x, y, self._pixmap)
        else:
            super().paintEvent(event)
