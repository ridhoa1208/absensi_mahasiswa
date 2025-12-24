from PyQt5.QtWidgets import (
    QWidget, QLabel, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QPushButton
)
from PyQt5.QtGui import QColor

from models.mahasiswa_model import MahasiswaModel


class MahasiswaListView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Daftar Mahasiswa - Status Absensi Hari Ini")
        self.resize(800, 500)
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout()

        title = QLabel("Daftar Mahasiswa - Status Absensi Hari Ini")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["NIM", "Nama", "Kelas", "Status Absensi", "Waktu"])

        # Set column widths
        self.table.setColumnWidth(0, 100)  # NIM
        self.table.setColumnWidth(1, 200)  # Nama
        self.table.setColumnWidth(2, 150)  # Kelas
        self.table.setColumnWidth(3, 120)  # Status
        self.table.setColumnWidth(4, 100)  # Waktu

        btn_refresh = QPushButton("🔄 Refresh")
        btn_refresh.clicked.connect(self.load_data)
        btn_refresh.setStyleSheet("padding: 8px; font-weight: bold;")

        layout.addWidget(title)
        layout.addWidget(self.table)
        layout.addWidget(btn_refresh)

        self.setLayout(layout)

    def load_data(self):
        data = MahasiswaModel.get_with_absensi_today()
        self.table.setRowCount(len(data))

        for row, mhs in enumerate(data):
            # NIM
            nim_item = QTableWidgetItem(mhs['nim'])
            self.table.setItem(row, 0, nim_item)

            # Nama
            nama_item = QTableWidgetItem(mhs['nama'])
            self.table.setItem(row, 1, nama_item)

            # Kelas
            kelas_item = QTableWidgetItem(mhs.get('nama_kelas', '-'))
            self.table.setItem(row, 2, kelas_item)

            # Status Absensi
            status = mhs['status']
            status_item = QTableWidgetItem(status)

            # Color coding for status
            if status == 'Hadir':
                status_item.setBackground(QColor('#d4edda'))  # Light green
            elif status == 'Alpha':
                status_item.setBackground(QColor('#f8d7da'))  # Light red
            else:
                status_item.setBackground(QColor('#fff3cd'))  # Light yellow

            self.table.setItem(row, 3, status_item)

            # Waktu (placeholder for now, can be enhanced later)
            waktu_item = QTableWidgetItem("-")
            self.table.setItem(row, 4, waktu_item)
