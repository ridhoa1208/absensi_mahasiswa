from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QFrame, QGridLayout, QHeaderView, QComboBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon
from controllers.mahasiswa_controller import MahasiswaController
from models.kelas_model import KelasModel

class MahasiswaView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = MahasiswaController()
        self.selected_id = None
        self.init_ui()
        self.load_data()
        self.apply_styles()

    def init_ui(self):
        self.setWindowTitle("Sistem Informasi Data Mahasiswa")
        self.resize(900, 700)
        
        # --- Root Layout ---
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # --- Header Section ---
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        
        title = QLabel("📚 DATA MAHASISWA")
        title.setObjectName("mainTitle")
        subtitle = QLabel("Kelola informasi mahasiswa dengan mudah dan cepat")
        subtitle.setObjectName("subTitle")
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        main_layout.addWidget(header_container)

        # --- Form Section (Card Style) ---
        form_card = QFrame()
        form_card.setObjectName("formCard")
        form_grid = QGridLayout(form_card)
        form_grid.setContentsMargins(25, 25, 25, 25)
        form_grid.setSpacing(15)

        # Labels & Inputs
        lbl_nim = QLabel("NIM Mahasiswa")
        self.nim_input = QLineEdit()
        self.nim_input.setPlaceholderText("Contoh: 21010123")

        lbl_nama = QLabel("Nama Lengkap")
        self.nama_input = QLineEdit()
        self.nama_input.setPlaceholderText("Masukkan nama sesuai ijazah...")

        lbl_kelas = QLabel("Kelas")
        self.kelas_combo = QComboBox()
        # Menambahkan min-height secara eksplisit agar sejajar
        self.kelas_combo.setFixedHeight(45) 
        self.load_kelas()

        # Menambahkan widget ke grid dengan alignment Vertikal Center
        form_grid.addWidget(lbl_nim, 0, 0, Qt.AlignVCenter)
        form_grid.addWidget(self.nim_input, 0, 1)
        form_grid.addWidget(lbl_nama, 1, 0, Qt.AlignVCenter)
        form_grid.addWidget(self.nama_input, 1, 1)
        form_grid.addWidget(lbl_kelas, 2, 0, Qt.AlignVCenter)
        form_grid.addWidget(self.kelas_combo, 2, 1)

        main_layout.addWidget(form_card)

        # --- Button Section ---
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)

        self.btn_tambah = QPushButton("➕ Tambah Data")
        self.btn_edit = QPushButton("✏️ Perbarui")
        self.btn_hapus = QPushButton("🗑️ Hapus")
        self.btn_clear = QPushButton("🔄 Reset")

        self.btn_tambah.setObjectName("btnTambah")
        self.btn_edit.setObjectName("btnEdit")
        self.btn_hapus.setObjectName("btnHapus")
        self.btn_clear.setObjectName("btnReset")

        buttons_layout.addWidget(self.btn_tambah)
        buttons_layout.addWidget(self.btn_edit)
        buttons_layout.addWidget(self.btn_hapus)
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.btn_clear)

        main_layout.addLayout(buttons_layout)

        # --- Table Section ---
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "NIM", "NAMA LENGKAP", "KELAS"])

        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Fixed)
        header.setSectionResizeMode(1, QHeaderView.Interactive)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.Fixed)
        self.table.setColumnWidth(0, 50)
        self.table.setColumnWidth(1, 150)
        self.table.setColumnWidth(3, 100)

        main_layout.addWidget(self.table)

        # --- Connections ---
        self.btn_tambah.clicked.connect(self.simpan_data)
        self.btn_edit.clicked.connect(self.ubah_data)
        self.btn_hapus.clicked.connect(self.hapus_data)
        self.btn_clear.clicked.connect(self.clear_form)
        self.table.cellClicked.connect(self.pilih_data)

        self.setLayout(main_layout)

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
                font-family: 'Segoe UI', Roboto, Helvetica;
            }
            
            #mainTitle {
                font-size: 24px;
                font-weight: 800;
                color: #1a1a1a;
                margin-bottom: -5px;
            }
            
            #subTitle {
                font-size: 13px;
                color: #64748b;
                margin-bottom: 10px;
            }
            
            #formCard {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 15px;
            }
            
            QLabel {
                font-size: 13px;
                font-weight: 600;
                color: #334155;
            }
            
            /* Penyesuaian Input dan Dropdown agar Seragam */
            QLineEdit, QComboBox {
                padding: 8px 12px;
                border: 1.5px solid #e2e8f0;
                border-radius: 8px;
                background-color: #f8fafc;
                font-size: 14px;
                min-height: 25px;
            }
            
            QLineEdit:focus, QComboBox:focus {
                border: 1.5px solid #3b82f6;
                background-color: #ffffff;
            }

            /* Styling Khusus Dropdown Kelas */
            QComboBox::drop-down {
                border: 0px;
            }
            
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #64748b;
                margin-right: 15px;
            }

            QComboBox QAbstractItemView {
                border: 1px solid #e2e8f0;
                selection-background-color: #3b82f6;
                background-color: white;
            }
            
            QPushButton {
                padding: 10px 18px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
            }
            
            #btnTambah { background-color: #2563eb; color: white; }
            #btnTambah:hover { background-color: #1d4ed8; }
            
            #btnEdit { background-color: #0d9488; color: white; }
            #btnEdit:hover { background-color: #0f766e; }
            
            #btnHapus { background-color: #dc2626; color: white; }
            #btnHapus:hover { background-color: #b91c1c; }
            
            #btnReset { background-color: #ffffff; color: #475569; border: 1px solid #cbd5e1; }
            #btnReset:hover { background-color: #f1f5f9; }
            
            QTableWidget {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 10px;
                gridline-color: #f1f5f9;
                outline: none;
            }
            
            QTableWidget::item {
                padding: 15px;
                color: #1e293b;
            }
            
            QTableWidget::item:selected {
                background-color: #eff6ff;
                color: #2563eb;
            }
            
            QHeaderView::section {
                background-color: #f8fafc;
                padding: 12px;
                border: none;
                border-bottom: 2px solid #e2e8f0;
                font-weight: bold;
                color: #475569;
                text-transform: uppercase;
                font-size: 11px;
            }
        """)

    def load_data(self):
        data = self.controller.get_all()
        self.table.setRowCount(len(data))
        for row, mhs in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(str(mhs['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(mhs['nim']))
            self.table.setItem(row, 2, QTableWidgetItem(mhs['nama']))
            self.table.setItem(row, 3, QTableWidgetItem(mhs['nama_kelas']))

        for i in range(len(data)):
            self.table.setRowHeight(i, 45)

    def simpan_data(self):
        nim = self.nim_input.text().strip()
        nama = self.nama_input.text().strip()
        kelas_id = self.kelas_combo.currentData()
        if not nim or not nama or not kelas_id:
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        success, msg = self.controller.tambah(nim, nama, kelas_id)
        if success:
            QMessageBox.information(self, "Berhasil", msg)
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.critical(self, "Gagal", msg)

    def pilih_data(self, row, column):
        self.selected_id = int(self.table.item(row, 0).text())
        self.nim_input.setText(self.table.item(row, 1).text())
        self.nama_input.setText(self.table.item(row, 2).text())
        kelas_name = self.table.item(row, 3).text()
        for i in range(self.kelas_combo.count()):
            if self.kelas_combo.itemText(i) == kelas_name:
                self.kelas_combo.setCurrentIndex(i)
                break
        self.btn_tambah.setEnabled(False)

    def ubah_data(self):
        if self.selected_id is None:
            QMessageBox.warning(self, "Peringatan", "Pilih data di tabel terlebih dahulu!")
            return

        kelas_id = self.kelas_combo.currentData()
        success, msg = self.controller.ubah(self.selected_id, self.nim_input.text(), self.nama_input.text(), kelas_id)
        if success:
            QMessageBox.information(self, "Berhasil", msg)
            self.load_data()
            self.clear_form()

    def hapus_data(self):
        if self.selected_id is None:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return
            
        res = QMessageBox.question(self, "Konfirmasi", "Hapus data ini?", QMessageBox.Yes | QMessageBox.No)
        if res == QMessageBox.Yes:
            success, msg = self.controller.hapus(self.selected_id)
            if success:
                self.load_data()
                self.clear_form()

    def load_kelas(self):
        self.kelas_combo.clear()
        kelas_data = KelasModel.get_all()
        for kelas in kelas_data:
            self.kelas_combo.addItem(kelas['nama_kelas'], kelas['id'])

    def clear_form(self):
        self.nim_input.clear()
        self.nama_input.clear()
        if self.kelas_combo.count() > 0:
            self.kelas_combo.setCurrentIndex(0)
        self.selected_id = None
        self.btn_tambah.setEnabled(True)
        self.table.clearSelection()