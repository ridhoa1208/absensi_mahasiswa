from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, 
    QFrame, QGridLayout, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor

from views.qr_scan_view import QRScanView
from models.absensi_model import AbsensiModel
from utils.excel_exporter import export_absensi_to_excel
from views.statistik_view import StatistikView
from views.mahasiswa_list_view import MahasiswaListView
from views.manual_absensi_view import ManualAbsensiView

class DosenDashboardView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Sistem Akademik - Dashboard Dosen")
        self.resize(700, 500)
        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        # Layout Utama
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # --- HEADER SECTION ---
        header_layout = QHBoxLayout()
        
        info_layout = QVBoxLayout()
        self.welcome_lbl = QLabel(f"Selamat Datang,")
        self.welcome_lbl.setObjectName("welcomeLabel")
        
        self.name_lbl = QLabel(f"Dosen {self.user['username'].upper()}")
        self.name_lbl.setObjectName("nameLabel")
        
        info_layout.addWidget(self.welcome_lbl)
        info_layout.addWidget(self.name_lbl)
        
        # Tombol Logout di pojok kanan atas
        self.btn_logout = QPushButton("Keluar")
        self.btn_logout.setObjectName("btnLogout")
        self.btn_logout.setFixedSize(120, 40)
        
        header_layout.addLayout(info_layout)
        header_layout.addStretch()
        header_layout.addWidget(self.btn_logout)
        
        main_layout.addLayout(header_layout)

        # --- GRID MENU SECTION ---
        grid_layout = QGridLayout()
        grid_layout.setSpacing(20)

        # Membuat tombol-tombol menu dengan gaya kartu
        self.btn_kelas = self.create_menu_button("👥", "Daftar\nMahasiswa", "#3498db")
        self.btn_absensi = self.create_menu_button("📷", "Absensi\nQR Scan", "#9b59b6")
        self.btn_manual = self.create_menu_button("📝", "Manual\nAbsensi", "#e67e22")
        self.btn_statistik = self.create_menu_button("📊", "Statistik\nAbsensi", "#f1c40f")
        self.btn_export = self.create_menu_button("📥", "Export\nExcel", "#2ecc71")

        grid_layout.addWidget(self.btn_kelas, 0, 0)
        grid_layout.addWidget(self.btn_absensi, 0, 1)
        grid_layout.addWidget(self.btn_manual, 0, 2)
        grid_layout.addWidget(self.btn_statistik, 1, 0)
        grid_layout.addWidget(self.btn_export, 1, 1)

        main_layout.addLayout(grid_layout)

        # --- SIGNALS ---
        self.btn_kelas.clicked.connect(self.open_daftar_mahasiswa)
        self.btn_absensi.clicked.connect(self.open_absensi_qr)
        self.btn_manual.clicked.connect(self.open_manual_absensi)
        self.btn_statistik.clicked.connect(self.open_statistik)
        self.btn_export.clicked.connect(self.export_absensi)
        self.btn_logout.clicked.connect(self.logout)

    def create_menu_button(self, icon, text, color):
        """Helper untuk membuat tombol berbentuk kartu (card)"""
        btn = QPushButton()
        btn.setFixedSize(280, 140)
        btn.setCursor(Qt.PointingHandCursor)
        
        # Layout di dalam tombol
        layout = QHBoxLayout(btn)
        
        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet(f"font-size: 40px; color: {color}; background: transparent; border: none;")
        
        text_lbl = QLabel(text)
        text_lbl.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50; background: transparent; border: none;")
        text_lbl.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)

        layout.addSpacing(20)
        layout.addWidget(icon_lbl)
        layout.addSpacing(20)
        layout.addWidget(text_lbl)
        layout.addStretch()
        
        # Efek bayangan (Shadow)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 30))
        btn.setGraphicsEffect(shadow)
        
        return btn

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
                font-family: 'Segoe UI', sans-serif;
            }
            #welcomeLabel {
                font-size: 16px;
                color: #7f8c8d;
            }
            #nameLabel {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
            }
            QPushButton {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: #fdfdfd;
                border: 1px solid #3498db;
            }
            #btnLogout {
                background-color: #e74c3c;
                color: white;
                font-weight: bold;
                border-radius: 8px;
                border: none;
            }
            #btnLogout:hover {
                background-color: #c0392b;
            }
        """)

    # --- FUNCTIONALITY ---
    def open_absensi_qr(self):
        self.qr_view = QRScanView()
        self.qr_view.show()

    def logout(self):
        confirm = QMessageBox.question(self, "Logout", "Apakah Pekerjaan Anda udah kelar?",
                                     QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            self.close()
 
    def export_absensi(self):
        data = AbsensiModel.get_all()
        if not data:
            QMessageBox.warning(self, "Kosong", "Data absensi masih kosong lek")
            return

        file_path = export_absensi_to_excel(data)
        QMessageBox.information(self, "Berhasil", f"Data berhasil diexport ke:\n{file_path}")

    def open_statistik(self):
        self.statistik_view = StatistikView()
        self.statistik_view.show()

    def open_daftar_mahasiswa(self):
        self.mahasiswa_list_view = MahasiswaListView()
        self.mahasiswa_list_view.show()

    def open_manual_absensi(self):
        self.manual_absensi_view = ManualAbsensiView()
        self.manual_absensi_view.show()
