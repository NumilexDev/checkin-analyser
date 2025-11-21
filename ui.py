from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton,
    QDateEdit, QFileDialog, QMessageBox
)
from PyQt6.QtCore import QDate
from processor import ReportGenerator
import os
from datetime import datetime

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Générateur de Rapport de Présence")
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        # Sélection du fichier
        self.file_label = QLabel("Fichier sélectionné : Aucun")
        self.layout.addWidget(self.file_label)
        self.choose_file_btn = QPushButton("Choisir le fichier")
        self.choose_file_btn.clicked.connect(self.choose_file)
        self.layout.addWidget(self.choose_file_btn)

        # Dates
        self.start_date_label = QLabel("Date de début :")
        self.layout.addWidget(self.start_date_label)
        self.start_date_edit = QDateEdit()
        self.start_date_edit.setCalendarPopup(True)
        self.start_date_edit.setDate(QDate.currentDate().addMonths(-1))
        self.layout.addWidget(self.start_date_edit)

        self.end_date_label = QLabel("Date de fin :")
        self.layout.addWidget(self.end_date_label)
        self.end_date_edit = QDateEdit()
        self.end_date_edit.setCalendarPopup(True)
        self.end_date_edit.setDate(QDate.currentDate())
        self.layout.addWidget(self.end_date_edit)

        # Bouton générer
        self.generate_btn = QPushButton("Générer le rapport")
        self.generate_btn.clicked.connect(self.generate_report)
        self.layout.addWidget(self.generate_btn)

        self.input_file = None

    def choose_file(self):
        file, _ = QFileDialog.getOpenFileName(self, "Sélectionner le fichier", "", "Fichiers texte (*.txt *.csv *.tsv)")
        if file:
            self.input_file = file
            self.file_label.setText(f"Fichier sélectionné : {file}")

    def generate_report(self):
        if not self.input_file:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un fichier.")
            return
        start_date = self.start_date_edit.date().toPyDate()
        end_date = self.end_date_edit.date().toPyDate()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = f"report_{timestamp}.xlsx"
        try:
            generator = ReportGenerator(self.input_file, start_date, end_date)
            generator.generate(output)
            QMessageBox.information(self, "Succès", f"Rapport généré avec succès : {output}")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la génération : {str(e)}")