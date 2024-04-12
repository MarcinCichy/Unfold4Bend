import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                             QListWidget, QLabel, QComboBox, QSpacerItem, QSizePolicy, QPushButton, QFileDialog)
from OpenFileDialog import OpenFileDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Główny widget i układ
        self.centralWidget = QWidget()
        self.setCentralWidget(self.centralWidget)
        self.mainLayout = QHBoxLayout()
        self.centralWidget.setLayout(self.mainLayout)

        # Lewa część: Opcje
        self.optionsLayout = QVBoxLayout()

        # Funkcja pomocnicza do tworzenia combo boxów z etykietami
        def createComboBoxWithLabel(labelText, items, maxWidth):
            layout = QVBoxLayout()  # Teraz używamy QVBoxLayout
            label = QLabel(labelText)
            comboBox = QComboBox()
            comboBox.addItems(items)
            comboBox.setMaximumWidth(maxWidth)
            layout.addWidget(label)
            layout.addWidget(comboBox)
            return layout, comboBox

        # Tworzenie i dodawanie combo boxów
        steelTypeLayout, self.steelTypeComboBox = createComboBoxWithLabel(
            "Gatunek stali:", ["czarna", "nierdzewna", "aluminium"], 120)
        self.optionsLayout.addLayout(steelTypeLayout)

        sheetThicknessLayout, self.sheetThicknessComboBox = createComboBoxWithLabel(
            "Grubość blachy (mm):", ["0,5", "0,8", "1", "1,5", "2", "2,5", "3", "4", "5", "6", "8", "10"], 40)
        self.optionsLayout.addLayout(sheetThicknessLayout)

        matrixChoiceLayout, self.matrixChoiceComboBox = createComboBoxWithLabel(
            "Wybór matrycy:", ["V10", "V16", "V24", "V50", "V63"], 50)
        self.optionsLayout.addLayout(matrixChoiceLayout)

        self.optionsLayout.addStretch()  # Dodatkowa przestrzeń na dole
        # Środkowa część: Wyświetlanie rysunków
        self.displayLayout = QVBoxLayout()
        self.displayLabel = QLabel("Wyświetlacz rysunków DXF")
        self.displayLayout.addWidget(self.displayLabel)
        self.displayLayout.addStretch()  # Pozwala na rozciąganie się pionowo

        # Prawa część: Lista rysunków  i przycisk do otwierania pliku
        self.dxfListLayout = QVBoxLayout()
        self.dxfList = QListWidget()
        self.dxfList.addItems(["Rysunek1.dxf", "Rysunek2.dxf"])
        self.dxfListLayout.addWidget(self.dxfList)


        self.openFileButton = QPushButton("Open File")
        # self.openFileButton.clicked.connect(self.open_file_dialog)
        self.openFileButton.clicked.connect(self.openFileDialog)
        self.dxfListLayout.addWidget(self.openFileButton)

        # Dodajemy sekcje do głównego układu z proporcjami
        self.mainLayout.addLayout(self.optionsLayout, 1)  # Opcje (1 część)
        self.mainLayout.addLayout(self.displayLayout, 3)  # Wyświetlanie (3 części)
        self.mainLayout.addWidget(self.dxfList, 1)       # Lista rysunków (1 część)

        # Ustawienia okna
        self.setWindowTitle("Przeglądarka rysunków DXF")
        self.resize(800, 600)  # Startowy rozmiar okna

    def openFileDialog(self):
        # Funkcja otwierająca okno dialogowe do wyboru plików
        fileName, _ = QFileDialog.getOpenFileName(self, "Open File", "", "DXF Files (*.dxf)")
        if fileName:
            print(f"Selected file: {fileName}")
            # Tutaj możesz dodać kod do wczytania i wyświetlenia pliku DXF

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mainWindow = MainWindow()
    mainWindow.show()
    sys.exit(app.exec_())
