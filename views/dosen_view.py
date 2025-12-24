from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QFrame, QGridLayout, QHeaderView
)
from PyQt5.QtCore import Qt
from controllers.dosen_controller import DosenController

class DosenView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = DosenController()
        self.selected_id = None
        self.init_ui()
        self.load_data()
        self.apply_styles()

    def init_ui(self):
        self.setWindowTitle("Manajemen Data Dosen")
        self.resize(950, 650)

        # Layout Utama
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # --- HEADER ---
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 10)
        
        title = QLabel("Data Master Dosen")
        title.setObjectName("headerTitle")
        subtitle = QLabel("Kelola akun dan informasi identitas dosen pengajar")
        subtitle.setObjectName("headerSubtitle")
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        main_layout.addWidget(header_container)

        # --- FORM SECTION (Grid Layout) ---
        form_frame = QFrame()
        form_frame.setObjectName("formContainer")
        form_layout = QGridLayout(form_frame)
        form_layout.setContentsMargins(20, 20, 20, 20)
        form_layout.setSpacing(15)

        # Inputs
        self.nidn_input = QLineEdit()
        self.nidn_input.setPlaceholderText("Masukkan NIDN...")
        
        self.nama_input = QLineEdit()
        self.nama_input.setPlaceholderText("Nama lengkap & gelar...")
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username login...")
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password baru/tetap...")
        self.password_input.setEchoMode(QLineEdit.Password)

        # Baris 1: NIDN & Nama
        form_layout.addWidget(QLabel("NIDN"), 0, 0)
        form_layout.addWidget(self.nidn_input, 1, 0)
        form_layout.addWidget(QLabel("Nama Lengkap"), 0, 1)
        form_layout.addWidget(self.nama_input, 1, 1)

        # Baris 2: Username & Password
        form_layout.addWidget(QLabel("Username"), 2, 0)
        form_layout.addWidget(self.username_input, 3, 0)
        form_layout.addWidget(QLabel("Password"), 2, 1)
        form_layout.addWidget(self.password_input, 3, 1)

        main_layout.addWidget(form_frame)

        # --- TOMBOL AKSI ---
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        self.btn_tambah = QPushButton("➕ Tambah Dosen")
        self.btn_tambah.setObjectName("btnTambah")
        
        self.btn_edit = QPushButton("✏️ Update")
        self.btn_edit.setObjectName("btnEdit")
        self.btn_edit.setEnabled(False)
        
        self.btn_hapus = QPushButton("🗑️ Hapus")
        self.btn_hapus.setObjectName("btnHapus")
        self.btn_hapus.setEnabled(False)

        self.btn_clear = QPushButton("🔄 Reset")
        self.btn_clear.setObjectName("btnSecondary")

        btn_layout.addWidget(self.btn_tambah)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_hapus)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_clear)

        main_layout.addLayout(btn_layout)

        # --- TABEL ---
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "NIDN", "NAMA DOSEN", "USERNAME"])
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Interactive)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.Interactive)

        main_layout.addWidget(self.table)

        # --- SIGNALS ---
        self.btn_tambah.clicked.connect(self.simpan_data)
        self.btn_edit.clicked.connect(self.ubah_data)
        self.btn_hapus.clicked.connect(self.hapus_data)
        self.btn_clear.clicked.connect(self.clear_form)
        self.table.cellClicked.connect(self.pilih_data)

    def apply_styles(self):
        # Menggunakan style yang sama dengan MahasiswaView untuk konsistensi
        self.setStyleSheet("""
            QWidget { background-color: #fcfcfc; font-family: 'Segoe UI'; }
            #headerTitle { font-size: 24px; font-weight: bold; color: #2c3e50; }
            #headerSubtitle { font-size: 13px; color: #7f8c8d; }
            #formContainer { background-color: white; border: 1px solid #e0e0e0; border-radius: 12px; }
            QLabel { font-weight: 600; color: #34495e; font-size: 13px; }
            QLineEdit { padding: 10px; border: 2px solid #eee; border-radius: 8px; background-color: #fafafa; }
            QLineEdit:focus { border-color: #3498db; background-color: white; }
            QPushButton { padding: 10px 18px; border-radius: 8px; font-weight: bold; }
            #btnTambah { background-color: #2ecc71; color: white; border: none; }
            #btnEdit { background-color: #3498db; color: white; border: none; }
            #btnHapus { background-color: #e74c3c; color: white; border: none; }
            #btnSecondary { background-color: #95a5a6; color: white; border: none; }
            QPushButton:disabled { background-color: #ecf0f1; color: #bdc3c7; }
            QTableWidget { border: 1px solid #e0e0e0; border-radius: 8px; background-color: white; }
            QHeaderView::section { background-color: #f8f9fa; padding: 12px; border: none; 
                                   border-bottom: 2px solid #3498db; font-weight: bold; }
        """)

    def load_data(self):
        data = self.controller.get_all()
        self.table.setRowCount(0)
        for row_index, row_data in enumerate(data):
            self.table.insertRow(row_index)
            self.table.setItem(row_index, 0, QTableWidgetItem(str(row_data['id'])))
            self.table.setItem(row_index, 1, QTableWidgetItem(str(row_data['nidn'])))
            self.table.setItem(row_index, 2, QTableWidgetItem(str(row_data['nama'])))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(row_data['username'] or "")))

    def pilih_data(self, row, column):
        self.selected_id = int(self.table.item(row, 0).text())
        self.nidn_input.setText(self.table.item(row, 1).text())
        self.nama_input.setText(self.table.item(row, 2).text())
        self.username_input.setText(self.table.item(row, 3).text())
        
        self.btn_edit.setEnabled(True)
        self.btn_hapus.setEnabled(True)
        self.btn_tambah.setEnabled(False)

    def simpan_data(self):
        res = self.get_inputs()
        if res:
            success, msg = self.controller.tambah(*res)
            if success:
                QMessageBox.information(self, "Berhasil", msg)
                self.load_data()
                self.clear_form()
            else:
                QMessageBox.critical(self, "Error", msg)

    def ubah_data(self):
        if self.selected_id:
            res = self.get_inputs()
            if res:
                success, msg = self.controller.ubah(self.selected_id, *res)
                if success:
                    QMessageBox.information(self, "Berhasil", msg)
                    self.load_data()
                    self.clear_form()

    def hapus_data(self):
        if self.selected_id:
            confirm = QMessageBox.question(self, "Konfirmasi", "Hapus data dosen ini?",
                                         QMessageBox.Yes | QMessageBox.No)
            if confirm == QMessageBox.Yes:
                success, msg = self.controller.hapus(self.selected_id)
                if success:
                    self.load_data()
                    self.clear_form()

    def get_inputs(self):
        nidn = self.nidn_input.text().strip()
        nama = self.nama_input.text().strip()
        user = self.username_input.text().strip()
        pwd = self.password_input.text().strip()
        
        if not nidn or not nama or not user:
            QMessageBox.warning(self, "Peringatan", "NIDN, Nama, dan Username wajib diisi!")
            return None
        return (nidn, nama, user, pwd)

    def clear_form(self):
        self.selected_id = None
        for input_field in [self.nidn_input, self.nama_input, self.username_input, self.password_input]:
            input_field.clear()
        self.btn_edit.setEnabled(False)
        self.btn_hapus.setEnabled(False)
        self.btn_tambah.setEnabled(True)