# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCalendarWidget, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QTabWidget,
    QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 700)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_root = QVBoxLayout(self.centralwidget)
        self.verticalLayout_root.setObjectName(u"verticalLayout_root")
        self.headerFrame = QFrame(self.centralwidget)
        self.headerFrame.setObjectName(u"headerFrame")
        self.headerFrame.setFrameShape(QFrame.StyledPanel)
        self.headerFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_header = QHBoxLayout(self.headerFrame)
        self.horizontalLayout_header.setSpacing(15)
        self.horizontalLayout_header.setObjectName(u"horizontalLayout_header")
        self.horizontalLayout_header.setContentsMargins(20, 10, 20, 10)
        self.labelLogo = QLabel(self.headerFrame)
        self.labelLogo.setObjectName(u"labelLogo")
        self.labelLogo.setMinimumSize(QSize(180, 70))
        self.labelLogo.setMaximumSize(QSize(250, 90))
        self.labelLogo.setPixmap(QPixmap(u"logo_assystem.png"))
        self.labelLogo.setScaledContents(True)
        self.labelLogo.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_header.addWidget(self.labelLogo)

        self.labelTitle = QLabel(self.headerFrame)
        self.labelTitle.setObjectName(u"labelTitle")
        self.labelTitle.setMinimumSize(QSize(300, 60))
        self.labelTitle.setAlignment(Qt.AlignVCenter|Qt.AlignLeft)

        self.horizontalLayout_header.addWidget(self.labelTitle)

        self.horizontalSpacer_header = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_header.addItem(self.horizontalSpacer_header)


        self.verticalLayout_root.addWidget(self.headerFrame)

        self.tabMain = QTabWidget(self.centralwidget)
        self.tabMain.setObjectName(u"tabMain")
        self.tabHome = QWidget()
        self.tabHome.setObjectName(u"tabHome")
        self.horizontalLayout_home = QHBoxLayout(self.tabHome)
        self.horizontalLayout_home.setObjectName(u"horizontalLayout_home")
        self.verticalLayout_home_left = QVBoxLayout()
        self.verticalLayout_home_left.setObjectName(u"verticalLayout_home_left")
        self.tableTasks = QTableWidget(self.tabHome)
        if (self.tableTasks.columnCount() < 4):
            self.tableTasks.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableTasks.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableTasks.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableTasks.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableTasks.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableTasks.setObjectName(u"tableTasks")
        self.tableTasks.setColumnCount(4)

        self.verticalLayout_home_left.addWidget(self.tableTasks)

        self.horizontalLayout_home_buttons = QHBoxLayout()
        self.horizontalLayout_home_buttons.setObjectName(u"horizontalLayout_home_buttons")
        self.btnAddTask = QPushButton(self.tabHome)
        self.btnAddTask.setObjectName(u"btnAddTask")

        self.horizontalLayout_home_buttons.addWidget(self.btnAddTask)

        self.btnEditTask = QPushButton(self.tabHome)
        self.btnEditTask.setObjectName(u"btnEditTask")

        self.horizontalLayout_home_buttons.addWidget(self.btnEditTask)

        self.btnDeleteTask = QPushButton(self.tabHome)
        self.btnDeleteTask.setObjectName(u"btnDeleteTask")

        self.horizontalLayout_home_buttons.addWidget(self.btnDeleteTask)

        self.btnMarkDone = QPushButton(self.tabHome)
        self.btnMarkDone.setObjectName(u"btnMarkDone")

        self.horizontalLayout_home_buttons.addWidget(self.btnMarkDone)


        self.verticalLayout_home_left.addLayout(self.horizontalLayout_home_buttons)


        self.horizontalLayout_home.addLayout(self.verticalLayout_home_left)

        self.verticalLayout_home_right = QVBoxLayout()
        self.verticalLayout_home_right.setObjectName(u"verticalLayout_home_right")
        self.calendarTasks = QCalendarWidget(self.tabHome)
        self.calendarTasks.setObjectName(u"calendarTasks")

        self.verticalLayout_home_right.addWidget(self.calendarTasks)

        self.labelTasksForDate = QLabel(self.tabHome)
        self.labelTasksForDate.setObjectName(u"labelTasksForDate")

        self.verticalLayout_home_right.addWidget(self.labelTasksForDate)

        self.listTasksForDate = QListWidget(self.tabHome)
        self.listTasksForDate.setObjectName(u"listTasksForDate")

        self.verticalLayout_home_right.addWidget(self.listTasksForDate)

        self.labelDescription = QLabel(self.tabHome)
        self.labelDescription.setObjectName(u"labelDescription")

        self.verticalLayout_home_right.addWidget(self.labelDescription)

        self.textDescription = QTextEdit(self.tabHome)
        self.textDescription.setObjectName(u"textDescription")

        self.verticalLayout_home_right.addWidget(self.textDescription)


        self.horizontalLayout_home.addLayout(self.verticalLayout_home_right)

        self.tabMain.addTab(self.tabHome, "")
        self.tabOverview = QWidget()
        self.tabOverview.setObjectName(u"tabOverview")
        self.verticalLayout_overview = QVBoxLayout(self.tabOverview)
        self.verticalLayout_overview.setObjectName(u"verticalLayout_overview")
        self.tableOverview = QTableWidget(self.tabOverview)
        if (self.tableOverview.columnCount() < 5):
            self.tableOverview.setColumnCount(5)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableOverview.setHorizontalHeaderItem(0, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableOverview.setHorizontalHeaderItem(1, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableOverview.setHorizontalHeaderItem(2, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableOverview.setHorizontalHeaderItem(3, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableOverview.setHorizontalHeaderItem(4, __qtablewidgetitem8)
        self.tableOverview.setObjectName(u"tableOverview")
        self.tableOverview.setColumnCount(5)

        self.verticalLayout_overview.addWidget(self.tableOverview)

        self.tabMain.addTab(self.tabOverview, "")
        self.tabNotes = QWidget()
        self.tabNotes.setObjectName(u"tabNotes")
        self.verticalLayout_notes = QVBoxLayout(self.tabNotes)
        self.verticalLayout_notes.setObjectName(u"verticalLayout_notes")
        self.noteTitle = QLineEdit(self.tabNotes)
        self.noteTitle.setObjectName(u"noteTitle")

        self.verticalLayout_notes.addWidget(self.noteTitle)

        self.noteContent = QTextEdit(self.tabNotes)
        self.noteContent.setObjectName(u"noteContent")

        self.verticalLayout_notes.addWidget(self.noteContent)

        self.btnSaveNote = QPushButton(self.tabNotes)
        self.btnSaveNote.setObjectName(u"btnSaveNote")

        self.verticalLayout_notes.addWidget(self.btnSaveNote)

        self.tabMain.addTab(self.tabNotes, "")
        self.tabMyNotes = QWidget()
        self.tabMyNotes.setObjectName(u"tabMyNotes")
        self.horizontalLayout_mynotes = QHBoxLayout(self.tabMyNotes)
        self.horizontalLayout_mynotes.setObjectName(u"horizontalLayout_mynotes")
        self.listNotes = QListWidget(self.tabMyNotes)
        self.listNotes.setObjectName(u"listNotes")
        self.listNotes.setMinimumWidth(250)

        self.horizontalLayout_mynotes.addWidget(self.listNotes)

        self.verticalLayout_note_detail = QVBoxLayout()
        self.verticalLayout_note_detail.setObjectName(u"verticalLayout_note_detail")
        self.labelNoteTitle = QLabel(self.tabMyNotes)
        self.labelNoteTitle.setObjectName(u"labelNoteTitle")

        self.verticalLayout_note_detail.addWidget(self.labelNoteTitle)

        self.labelNoteDate = QLabel(self.tabMyNotes)
        self.labelNoteDate.setObjectName(u"labelNoteDate")

        self.verticalLayout_note_detail.addWidget(self.labelNoteDate)

        self.textNoteContent = QTextEdit(self.tabMyNotes)
        self.textNoteContent.setObjectName(u"textNoteContent")
        self.textNoteContent.setReadOnly(True)

        self.verticalLayout_note_detail.addWidget(self.textNoteContent)

        self.horizontalLayout_note_buttons = QHBoxLayout()
        self.horizontalLayout_note_buttons.setObjectName(u"horizontalLayout_note_buttons")
        self.btnEditNote = QPushButton(self.tabMyNotes)
        self.btnEditNote.setObjectName(u"btnEditNote")

        self.horizontalLayout_note_buttons.addWidget(self.btnEditNote)

        self.btnDeleteNote = QPushButton(self.tabMyNotes)
        self.btnDeleteNote.setObjectName(u"btnDeleteNote")

        self.horizontalLayout_note_buttons.addWidget(self.btnDeleteNote)


        self.verticalLayout_note_detail.addLayout(self.horizontalLayout_note_buttons)


        self.horizontalLayout_mynotes.addLayout(self.verticalLayout_note_detail)

        self.tabMain.addTab(self.tabMyNotes, "")
        self.tabGantt = QWidget()
        self.tabGantt.setObjectName(u"tabGantt")
        self.verticalLayout_gantt = QVBoxLayout(self.tabGantt)
        self.verticalLayout_gantt.setSpacing(0)
        self.verticalLayout_gantt.setObjectName(u"verticalLayout_gantt")
        self.verticalLayout_gantt.setContentsMargins(0, 0, 0, 0)
        self.tabMain.addTab(self.tabGantt, "")

        self.verticalLayout_root.addWidget(self.tabMain)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1100, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabMain.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"AssystTask", None))
        self.labelTitle.setText(QCoreApplication.translate("MainWindow", u"AssystTask", None))
        ___qtablewidgetitem = self.tableTasks.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Titre", None));
        ___qtablewidgetitem1 = self.tableTasks.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Assign\u00e9 \u00e0", None));
        ___qtablewidgetitem2 = self.tableTasks.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Statut", None));
        ___qtablewidgetitem3 = self.tableTasks.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u00c9ch\u00e9ance", None));
        self.btnAddTask.setText(QCoreApplication.translate("MainWindow", u"Nouvelle t\u00e2che", None))
        self.btnEditTask.setText(QCoreApplication.translate("MainWindow", u"Modifier", None))
        self.btnDeleteTask.setText(QCoreApplication.translate("MainWindow", u"Supprimer", None))
        self.btnMarkDone.setText(QCoreApplication.translate("MainWindow", u"Marquer termin\u00e9", None))
        self.labelTasksForDate.setText(QCoreApplication.translate("MainWindow", u"T\u00e2ches pour cette date", None))
        self.labelDescription.setText(QCoreApplication.translate("MainWindow", u"Description", None))
        self.tabMain.setTabText(self.tabMain.indexOf(self.tabHome), QCoreApplication.translate("MainWindow", u"Accueil", None))
        ___qtablewidgetitem4 = self.tableOverview.horizontalHeaderItem(0)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem5 = self.tableOverview.horizontalHeaderItem(1)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"Titre", None));
        ___qtablewidgetitem6 = self.tableOverview.horizontalHeaderItem(2)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Assign\u00e9 \u00e0", None));
        ___qtablewidgetitem7 = self.tableOverview.horizontalHeaderItem(3)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Statut", None));
        ___qtablewidgetitem8 = self.tableOverview.horizontalHeaderItem(4)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"\u00c9ch\u00e9ance", None));
        self.tabMain.setTabText(self.tabMain.indexOf(self.tabOverview), QCoreApplication.translate("MainWindow", u"Vue globale", None))
        self.noteTitle.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Titre de la note", None))
        self.noteContent.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Contenu de la note...", None))
        self.btnSaveNote.setText(QCoreApplication.translate("MainWindow", u"Enregistrer la note", None))
        self.tabMain.setTabText(self.tabMain.indexOf(self.tabNotes), QCoreApplication.translate("MainWindow", u"Bloc-notes", None))
        self.labelNoteTitle.setText(QCoreApplication.translate("MainWindow", u"S\u00e9lectionnez une note", None))
        self.labelNoteDate.setText(QCoreApplication.translate("MainWindow", u"Cr\u00e9\u00e9e le : --", None))
        self.textNoteContent.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Le contenu de la note s'affichera ici...", None))
        self.btnEditNote.setText(QCoreApplication.translate("MainWindow", u"Modifier", None))
        self.btnDeleteNote.setText(QCoreApplication.translate("MainWindow", u"Supprimer", None))
        self.tabMain.setTabText(self.tabMain.indexOf(self.tabMyNotes), QCoreApplication.translate("MainWindow", u"Mes notes", None))
        self.tabMain.setTabText(self.tabMain.indexOf(self.tabGantt), QCoreApplication.translate("MainWindow", u"Gantt", None))
    # retranslateUi

