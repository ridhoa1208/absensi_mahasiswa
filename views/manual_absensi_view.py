from PyQt5.QtWidgets import (
    QDialog, QLabel, QComboBox, QPushButton,
    QVBoxLayout, QHBoxLayout, QFormLayout,
    QMessageBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QGroupBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor

from models.mahasiswa_model import MahasiswaModel
from models.absensi_model import AbsensiModel
from datetime import date


class ManualAbsensiView(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Manual Absensi - Izin/Sakit")
        self.setModal(True)
        self.resize(900, 600)
        self.init_ui()
        self.load_students()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # Title
        title = QLabel("Manual Absensi - Tandai Izin/Sakit")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(title)

        # Student selection group
        selection_group = QGroupBox("Pilih Mahasiswa")
        selection_layout = QFormLayout()

        self.student_combo = QComboBox()
        self.student_combo.setStyleSheet("padding: 5px; font-size: 14px;")
        selection_layout.addRow("Mahasiswa:", self.student_combo)

        self.status_combo = QComboBox()
        self.status_combo.addItems(["Izin", "Sakit", "Alpha"])
        self.status_combo.setStyleSheet("padding: 5px; font-size: 14px;")
        selection_layout.addRow("Status:", self.status_combo)

        selection_group.setLayout(selection_layout)
        layout.addWidget(selection_group)

        # Buttons
        button_layout = QHBoxLayout()

        self.btn_save = QPushButton("💾 Simpan Absensi")
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        self.btn_save.clicked.connect(self.save_manual_absensi)

        self.btn_refresh = QPushButton("🔄 Refresh Daftar")
        self.btn_refresh.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.btn_refresh.clicked.connect(self.load_students)

        button_layout.addWidget(self.btn_save)
        button_layout.addWidget(self.btn_refresh)
        button_layout.addStretch()

        layout.addLayout(button_layout)

        # Students table
        table_group = QGroupBox("Daftar Mahasiswa - Status Hari Ini")
        table_layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["NIM", "Nama", "Kelas", "Status", "Waktu"])

        # Set column widths
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setColumnWidth(0, 100)  # NIM
        self.table.setColumnWidth(1, 200)  # Nama
        self.table.setColumnWidth(2, 120)  # Kelas
        self.table.setColumnWidth(3, 100)  # Status
        self.table.setColumnWidth(4, 80)   # Waktu

        table_layout.addWidget(self.table)
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)

    def load_students(self):
        """Load students and their current attendance status"""
        try:
            data = MahasiswaModel.get_with_absensi_today()
            self.table.setRowCount(len(data))

            # Clear combo box
            self.student_combo.clear()

            for row, mhs in enumerate(data):
                nim = mhs['nim']
                nama = mhs['nama']
                kelas = mhs.get('nama_kelas', '-')
                status = mhs['status']

                # Add to combo box
                display_text = f"{nim} - {nama} ({kelas})"
                self.student_combo.addItem(display_text, nim)

                # Fill table
                self.table.setItem(row, 0, QTableWidgetItem(nim))
                self.table.setItem(row, 1, QTableWidgetItem(nama))
                self.table.setItem(row, 2, QTableWidgetItem(kelas))

                status_item = QTableWidgetItem(status)
                # Color coding
                if status == 'Hadir':
                    status_item.setBackground(QColor('#d4edda'))
                elif status == 'Alpha':
                    status_item.setBackground(QColor('#f8d7da'))
                elif status == 'Izin':
                    status_item.setBackground(QColor('#fff3cd'))
                elif status == 'Sakit':
                    status_item.setBackground(QColor('#f8d7da'))

                self.table.setItem(row, 3, status_item)
                self.table.setItem(row, 4, QTableWidgetItem("-"))  # Placeholder for time

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memuat data mahasiswa: {str(e)}")

    def save_manual_absensi(self):
        """Save manual attendance for selected student"""
        try:
            if self.student_combo.currentIndex() == -1:
                QMessageBox.warning(self, "Peringatan", "Pilih mahasiswa terlebih dahulu!")
                return

            nim = self.student_combo.currentData()
            status = self.status_combo.currentText()
            tanggal = date.today().isoformat()

            # Confirm action
            reply = QMessageBox.question(
                self, "Konfirmasi",
                f"Apakah Anda yakin ingin menandai mahasiswa dengan NIM {nim} sebagai '{status}'?",
                QMessageBox.Yes | QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                AbsensiModel.simpan_absensi_manual(nim, tanggal, status)
                QMessageBox.information(self, "Berhasil", f"Absensi manual berhasil disimpan untuk NIM {nim}")
                self.load_students()  # Refresh the table

        except ValueError as e:
            QMessageBox.warning(self, "Peringatan", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan absensi: {str(e)}")
