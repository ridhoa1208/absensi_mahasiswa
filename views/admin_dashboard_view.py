from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, 
    QHBoxLayout, QMessageBox, QFrame, QGridLayout, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

from models.mahasiswa_model import MahasiswaModel
from models.user_model import UserModel
from models.absensi_model import AbsensiModel
from views.statistik_view import StatistikView
from views.mahasiswa_view import MahasiswaView
from views.dosen_view import DosenView
from utils.qr_generator import generate_qr

class AdminDashboardView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Admin Panel - Sistem Absensi")
        self.setFixedSize(900, 600)  # Ukuran sedikit lebih besar agar lega
        self.setObjectName("MainWindow")
        self.init_ui()

    def init_ui(self):
        # ===== STYLESHEET (CSS-like) =====
        self.setStyleSheet("""
            #MainWindow {
                background-color: #f5f6fa;
            }
            #Sidebar {
                background-color: #2f3640;
                min-width: 200px;
                max-width: 200px;
            }
            QLabel {
                color: #2f3640;
                font-family: 'Segoe UI', sans-serif;
            }
            #Title {
                font-size: 22px;
                font-weight: bold;
                margin-bottom: 20px;
                color: #2f3640;
            }
            #Card {
                background-color: white;
                border-radius: 10px;
                padding: 15px;
            }
            #CardLabel {
                font-size: 14px;
                color: #7f8c8d;
            }
            #CardValue {
                font-size: 20px;
                font-weight: bold;
                color: #2f3640;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            #BtnSecondary {
                background-color: #9b59b6;
            }
            #BtnSecondary:hover {
                background-color: #8e44ad;
            }
            #BtnLogout {
                background-color: #e74c3c;
                margin-top: 20px;
            }
            #BtnLogout:hover {
                background-color: #c0392b;
            }
            #SidebarBtn {
                background-color: transparent;
                text-align: left;
                padding-left: 20px;
                border-radius: 0px;
            }
            #SidebarBtn:hover {
                background-color: #3d4654;
            }
        """)

        # ===== MAIN LAYOUT =====
        layout_utama = QHBoxLayout(self)
        layout_utama.setContentsMargins(0, 0, 0, 0)
        layout_utama.setSpacing(0)

        # ===== SIDEBAR =====
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar_layout = QVBoxLayout(sidebar)

        logo_app = QLabel("ADMIN PANEL")
        logo_app.setStyleSheet("color: white; font-size: 18px; font-weight: bold; margin: 20px 0;")
        logo_app.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(logo_app)

        # Navigasi Sidebar
        nav_items = [
            ("Statistik", self.open_statistik),
            ("Data Mahasiswa", self.open_mahasiswa),
            ("Data Dosen", self.open_dosen),
            ("Generate QR", self.generate_qr_codes)
        ]

        for text, func in nav_items:
            btn = QPushButton(text)
            btn.setObjectName("SidebarBtn")
            btn.clicked.connect(func)
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch() # Mendorong logout ke bawah

        btn_logout = QPushButton("Keluar")
        btn_logout.setObjectName("BtnLogout")
        btn_logout.clicked.connect(self.logout)
        sidebar_layout.addWidget(btn_logout)

        layout_utama.addWidget(sidebar)

        # ===== CONTENT AREA =====
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(30, 30, 30, 30)

        # Header Content
        header_label = QLabel(f"Selamat Datang, {self.user['username']}")
        header_label.setObjectName("Title")
        content_layout.addWidget(header_label)

        # Grid untuk Kartu Statistik
        grid_cards = QGridLayout()
        grid_cards.setSpacing(20)

        # Data Statistik
        stats = [
            ("Mahasiswa", MahasiswaModel.count_all(), "#3498db"),
            ("Dosen", UserModel.count_dosen(), "#2ecc71"),
            ("Absen Hari Ini", AbsensiModel.absensi_hari_ini(), "#f1c40f"),
            ("Total Absensi", AbsensiModel.total_absensi(), "#e67e22")
        ]

        for i, (label, value, color) in enumerate(stats):
            card = self.create_card(label, str(value), color)
            grid_cards.addWidget(card, i // 2, i % 2) # Membuat grid 2x2

        content_layout.addLayout(grid_cards)
        content_layout.addStretch() # Menjaga kartu tetap di atas

        layout_utama.addWidget(content_widget)

    def create_card(self, title, value, accent_color):
        """Fungsi helper untuk membuat kartu statistik yang cantik"""
        card = QFrame()
        card.setObjectName("Card")
        
        # Efek Shadow
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 40))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        
        lbl_title = QLabel(title)
        lbl_title.setObjectName("CardLabel")
        
        lbl_value = QLabel(value)
        lbl_value.setObjectName("CardValue")
        lbl_value.setStyleSheet(f"color: {accent_color};") # Warna angka sesuai kategori

        layout.addWidget(lbl_title)
        layout.addWidget(lbl_value)
        
        return card

    # --- Methods tetap sama namun dengan UX yang lebih baik ---
    def open_statistik(self):
        self.statistik = StatistikView()
        self.statistik.show()

    def open_mahasiswa(self):
        self.mhs_view = MahasiswaView()
        self.mhs_view.show()

    def open_dosen(self):
        self.dosen_view = DosenView()
        self.dosen_view.show()

    def generate_qr_codes(self):
        try:
            mahasiswa_list = MahasiswaModel.get_all()
            for mhs in mahasiswa_list:
                generate_qr(mhs['nim'], mhs['nama'])
            QMessageBox.information(self, "Sukses", "QR Codes berhasil di-generate untuk semua mahasiswa!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal generate QR: {str(e)}")

    def logout(self):
        reply = QMessageBox.question(self, "Konfirmasi", "Apakah Anda yakin ingin keluar dari Aplikasi?", 
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.close()