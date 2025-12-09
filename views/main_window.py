import os
from PySide6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QInputDialog,
    QLineEdit,
    QAbstractItemView,
    QTableWidgetItem,
    QListWidgetItem,
)
from PySide6.QtCore import QDate, Qt, QSize
from PySide6.QtGui import QFont
from .ui_main_window import Ui_MainWindow
from .gantt_widget import GanttWidget
from .task_dialog import TaskDialog
from models.task_model import TaskRepository, Task
from models.note_model import NoteRepository, Note


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.repo = TaskRepository("data/tasks.json")
        self.note_repo = NoteRepository("data/notes.json")
        
        # Charger l'UI générée
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Cacher complètement le logo
        self.ui.labelLogo.hide()
        
        # Styliser le titre - taille réduite pour éviter la coupure
        title_font = QFont("Poppins", 38, QFont.Bold)
        title_font.setLetterSpacing(QFont.AbsoluteSpacing, 2)
        self.ui.labelTitle.setFont(title_font)
        self.ui.labelTitle.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.ui.labelTitle.setStyleSheet("""
            QLabel#labelTitle {
                color: #ffffff;
                background: transparent;
                padding-left: 30px;
                margin-top: 5px;
                margin-bottom: 5px;
            }
        """)

        # Initialiser le widget Gantt
        self.gantt_widget = GanttWidget(self.repo)
        self.ui.verticalLayout_gantt.addWidget(self.gantt_widget)

        self._setup_table()
        self._setup_overview_table()
        self._connect_signals()

        self.refresh_table()
        self.refresh_overview_table()
        self.refresh_tasks_for_selected_date()
        self.refresh_notes_list()
        self.refresh_gantt()

    def _setup_table(self):
        self.ui.tableTasks.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.tableTasks.setSelectionMode(QAbstractItemView.SingleSelection)
        self.ui.tableTasks.setAlternatingRowColors(True)
        self.ui.tableTasks.horizontalHeader().setStretchLastSection(True)

    def _setup_overview_table(self):
        self.ui.tableOverview.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.tableOverview.setSelectionMode(QAbstractItemView.SingleSelection)
        self.ui.tableOverview.setAlternatingRowColors(True)
        self.ui.tableOverview.horizontalHeader().setStretchLastSection(True)

    def _connect_signals(self):
        self.ui.btnAddTask.clicked.connect(self.add_task)
        self.ui.btnEditTask.clicked.connect(self.edit_task)
        self.ui.btnDeleteTask.clicked.connect(self.delete_task)
        self.ui.btnMarkDone.clicked.connect(self.mark_done)
        self.ui.btnSaveNote.clicked.connect(self.save_note)
        
        # Connexions pour l'onglet "Mes notes"
        self.ui.btnEditNote.clicked.connect(self.edit_note)
        self.ui.btnDeleteNote.clicked.connect(self.delete_note)
        self.ui.listNotes.itemSelectionChanged.connect(self.on_note_selection_changed)

        self.ui.tableTasks.itemSelectionChanged.connect(self.on_table_selection_changed)
        self.ui.calendarTasks.selectionChanged.connect(self.refresh_tasks_for_selected_date)
        
        # Rafraîchir le Gantt quand on change d'onglet
        self.ui.tabMain.currentChanged.connect(self.on_tab_changed)

    def refresh_table(self):
        print("\n🔄 refresh_table() appelé")
        tasks = self.repo.get_all_tasks()
        print(f"📊 Nombre de tâches à afficher: {len(tasks)}")
        
        self.ui.tableTasks.setRowCount(len(tasks))
        
        for row, task in enumerate(tasks):
            print(f"  Ligne {row}: {task.title} | {task.assignee} | {task.status} | {task.start_date} → {task.due_date}")
            
            self.ui.tableTasks.setItem(row, 0, self._new_item(task.title))
            self.ui.tableTasks.setItem(row, 1, self._new_item(task.assignee))
            self.ui.tableTasks.setItem(row, 2, self._new_item(task.status))
            
            # Afficher les dates
            if task.start_date and task.start_date != task.due_date:
                date_text = f"{task.start_date} → {task.due_date}"
            else:
                date_text = task.due_date if task.due_date else "N/A"
            
            self.ui.tableTasks.setItem(row, 3, self._new_item(date_text))
            self.ui.tableTasks.item(row, 0).setData(32, task.id)
        
        print(f"✅ Tableau rafraîchi avec {len(tasks)} lignes\n")

    def refresh_overview_table(self):
        tasks = self.repo.get_all_tasks()
        self.ui.tableOverview.setRowCount(len(tasks))
        for row, task in enumerate(tasks):
            self.ui.tableOverview.setItem(row, 0, self._new_item(str(task.id)))
            self.ui.tableOverview.setItem(row, 1, self._new_item(task.title))
            self.ui.tableOverview.setItem(row, 2, self._new_item(task.assignee))
            self.ui.tableOverview.setItem(row, 3, self._new_item(task.status))
            
            # Afficher la période
            start = getattr(task, 'start_date', '')
            if start and start != task.due_date:
                date_text = f"{start} → {task.due_date}"
            else:
                date_text = task.due_date if task.due_date else "N/A"
                
            self.ui.tableOverview.setItem(row, 4, self._new_item(date_text))

    def refresh_tasks_for_selected_date(self):
        qdate = self.ui.calendarTasks.selectedDate()
        date_str = qdate.toString("yyyy-MM-dd")
        tasks = self.repo.get_tasks_by_date(date_str)

        self.ui.listTasksForDate.clear()
        for task in tasks:
            self.ui.listTasksForDate.addItem(f"{task.title} ({task.status})")

    def _new_item(self, text):
        item = QTableWidgetItem(text)
        return item

    def get_selected_task(self):
        selected_items = self.ui.tableTasks.selectedItems()
        if not selected_items:
            return None
        row = selected_items[0].row()
        item = self.ui.tableTasks.item(row, 0)
        task_id = item.data(32)
        return self.repo.get_task_by_id(task_id)

    def on_table_selection_changed(self):
        task = self.get_selected_task()
        if not task:
            self.ui.textDescription.clear()
            return
        self.ui.textDescription.setPlainText(task.description)

    def on_tab_changed(self, index):
        # Si on ouvre l'onglet Gantt (index 2 maintenant), rafraîchir
        if index == 2:
            self.refresh_gantt()
    
    def refresh_gantt(self):
        if hasattr(self, 'gantt_widget'):
            self.gantt_widget.refresh()

    def add_task(self):
        dialog = TaskDialog(self)
        
        if dialog.exec():
            data = dialog.get_task_data()
            
            self.repo.add_task(
                title=data['title'],
                description=data['description'],
                start_date=data['start_date'],
                due_date=data['due_date'],
                assignee=data['assignee']
            )
            
            self.refresh_table()
            self.refresh_overview_table()
            self.refresh_tasks_for_selected_date()
            self.refresh_gantt()
            
            QMessageBox.information(self, "Succès", f"Tâche '{data['title']}' créée avec succès!")

    def edit_task(self):
        task = self.get_selected_task()
        if not task:
            QMessageBox.warning(self, "Modifier", "Aucune tâche sélectionnée.")
            return

        dialog = TaskDialog(self, task=task)
        
        if dialog.exec():
            data = dialog.get_task_data()
            
            task.title = data['title']
            task.assignee = data['assignee']
            task.description = data['description']
            task.start_date = data['start_date']
            task.due_date = data['due_date']

            self.repo.update_task(task)
            self.refresh_table()
            self.refresh_overview_table()
            self.refresh_tasks_for_selected_date()
            self.refresh_gantt()
            
            QMessageBox.information(self, "Succès", "Tâche modifiée avec succès!")

    def delete_task(self):
        print("\n🗑️ delete_task() appelé")
        task = self.get_selected_task()
        if not task:
            print("⚠️ Aucune tâche sélectionnée")
            QMessageBox.warning(self, "Supprimer", "Aucune tâche sélectionnée.")
            return

        print(f"📝 Tâche sélectionnée: ID:{task.id} | {task.title}")

        reply = QMessageBox.question(
            self,
            "Supprimer",
            f"Supprimer la tâche '{task.title}' ?",
            QMessageBox.Yes | QMessageBox.No,
        )
        
        if reply != QMessageBox.Yes:
            print("❌ Suppression annulée par l'utilisateur")
            return

        print(f"✅ Suppression confirmée, appel de delete_task({task.id})")
        self.repo.delete_task(task.id)
        self.ui.textDescription.clear()
        
        print("🔄 Rafraîchissement des vues...")
        self.refresh_table()
        self.refresh_overview_table()
        self.refresh_tasks_for_selected_date()
        self.refresh_gantt()
        print("✅ Suppression terminée\n")

    def mark_done(self):
        task = self.get_selected_task()
        if not task:
            QMessageBox.warning(self, "Terminer", "Aucune tâche sélectionnée.")
            return

        task.status = "DONE"
        self.repo.update_task(task)
        self.refresh_table()
        self.refresh_overview_table()
        self.refresh_tasks_for_selected_date()
        self.refresh_gantt()

    def save_note(self):
        title = self.ui.noteTitle.text().strip()
        content = self.ui.noteContent.toPlainText()
        
        if not title:
            QMessageBox.warning(self, "Enregistrer note", "Veuillez entrer un titre.")
            return
        
        self.note_repo.add_note(title=title, content=content)
        QMessageBox.information(self, "Succès", f"Note '{title}' enregistrée avec succès!")
        self.ui.noteTitle.clear()
        self.ui.noteContent.clear()
        self.refresh_notes_list()

    def refresh_notes_list(self):
        if not hasattr(self.ui, 'listNotes'):
            return
        self.ui.listNotes.clear()
        notes = self.note_repo.get_all_notes()
        for note in notes:
            item = QListWidgetItem(f"📝 {note.title}")
            item.setData(32, note.id)
            self.ui.listNotes.addItem(item)

    def on_note_selection_changed(self):
        if not hasattr(self.ui, 'listNotes'):
            return
        selected_items = self.ui.listNotes.selectedItems()
        if not selected_items:
            if hasattr(self.ui, 'labelNoteTitle'):
                self.ui.labelNoteTitle.setText("Titre de la note")
            if hasattr(self.ui, 'labelNoteDate'):
                self.ui.labelNoteDate.setText("Créée le : --")
            if hasattr(self.ui, 'textNoteContent'):
                self.ui.textNoteContent.clear()
            return
        
        note_id = selected_items[0].data(32)
        note = self.note_repo.get_note_by_id(note_id)
        
        if note and hasattr(self.ui, 'labelNoteTitle'):
            self.ui.labelNoteTitle.setText(note.title)
            if hasattr(self.ui, 'labelNoteDate'):
                self.ui.labelNoteDate.setText(f"Créée le : {note.created_at} | Modifiée : {note.updated_at}")
            if hasattr(self.ui, 'textNoteContent'):
                self.ui.textNoteContent.setPlainText(note.content)

    def edit_note(self):
        selected_items = self.ui.listNotes.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Modifier", "Aucune note sélectionnée.")
            return
        
        note_id = selected_items[0].data(32)
        note = self.note_repo.get_note_by_id(note_id)
        
        if not note:
            return
        
        title, ok = QInputDialog.getText(self, "Modifier note", "Titre:", QLineEdit.Normal, note.title)
        if not ok or not title.strip():
            return
        
        content, ok = QInputDialog.getMultiLineText(self, "Modifier note", "Contenu:", note.content)
        if not ok:
            content = note.content
        
        note.title = title.strip()
        note.content = content
        self.note_repo.update_note(note)
        
        self.refresh_notes_list()
        self.on_note_selection_changed()
        QMessageBox.information(self, "Succès", "Note modifiée avec succès!")

    def delete_note(self):
        selected_items = self.ui.listNotes.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Supprimer", "Aucune note sélectionnée.")
            return
        
        note_id = selected_items[0].data(32)
        note = self.note_repo.get_note_by_id(note_id)
        
        if not note:
            return
        
        reply = QMessageBox.question(
            self,
            "Supprimer",
            f"Supprimer la note '{note.title}' ?",
            QMessageBox.Yes | QMessageBox.No,
        )
        
        if reply != QMessageBox.Yes:
            return
        
        self.note_repo.delete_note(note_id)
        self.ui.labelNoteTitle.setText("Sélectionnez une note")
        self.ui.labelNoteDate.setText("Créée le : --")
        self.ui.textNoteContent.clear()
        self.refresh_notes_list()
        QMessageBox.information(self, "Succès", "Note supprimée avec succès!")
