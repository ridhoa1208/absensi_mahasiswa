import cv2
from pyzbar.pyzbar import decode
from datetime import date
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QMessageBox
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QImage, QPixmap


from models.absensi_model import AbsensiModel

class QRScanView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Scan QR Absensi")
        self.setFixedSize(640, 520)  

        self.layout = QVBoxLayout()
        
        # Membuat label untuk menampilkan gambar kamera
        self.label_kamera = QLabel("Memulai Kamera...")
        self.label_kamera.setAlignment(Qt.AlignCenter)
        self.label_kamera.setStyleSheet("background-color: black; color: white;") # Background hitam agar rapi
        
        self.layout.addWidget(self.label_kamera)
        self.setLayout(self.layout)

        # --- 2. SETUP KAMERA & TIMER ---
        self.cap = cv2.VideoCapture(0)
        
        # Timer adalah solusi agar GUI tidak "Freeze" atau putih kosong
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)  # Update setiap 30 milidetik

    def update_frame(self):
        """Fungsi ini berjalan terus menerus untuk mengambil gambar dari kamera"""
        ret, frame = self.cap.read()
        if ret:
            # Cari QR Code di frame yang sedang diambil
            for qr in decode(frame):
                data = qr.data.decode('utf-8')
                self.timer.stop()  # Berhentikan kamera sementara jika QR terdeteksi
                self.proses_qr(data)
                return

            # Mengubah warna BGR (OpenCV) ke RGB (PyQt)
            rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_image.shape
            bytes_per_line = ch * w
            
            # Konversi ke format yang bisa dibaca PyQt
            convert_to_qt_format = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
            p = convert_to_qt_format.scaled(640, 480, Qt.KeepAspectRatio)
            
            # Tampilkan ke label_kamera
            self.label_kamera.setPixmap(QPixmap.fromImage(p))

    def proses_qr(self, data):
        """Logika pengecekan data QR"""
        try:
            # Memisahkan NIM dan Tanggal dari data QR (format: NIM|YYYY-MM-DD)
            nim, tanggal_qr = data.split("|")
            hari_ini = date.today().isoformat()

            if tanggal_qr != hari_ini:
                QMessageBox.warning(self, "Gagal", "QR tidak valid (QR sudah kadaluarsa)")
                self.timer.start(30) # Mulai scan lagi
                return

            # Cek apakah mahasiswa sudah absen
            if AbsensiModel.sudah_absen(nim, hari_ini):
                QMessageBox.warning(self, "Gagal", f"Mahasiswa dengan NIM {nim} sudah absen hari ini")
                self.timer.start(30) # Mulai scan lagi
                return

            # Jika lolos validasi, simpan ke database
            AbsensiModel.simpan_absensi(nim, hari_ini)
            QMessageBox.information(self, "Sukses", f"Absensi berhasil untuk NIM: {nim}")
            self.close() # Tutup jendela scan setelah sukses

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Format QR tidak dikenali: {str(e)}")
            self.timer.start(30) # Mulai scan lagi jika salah format

    def closeEvent(self, event):
        """Fungsi otomatis dipanggil saat jendela ditutup (tombol X)"""
        if self.cap.isOpened():
            self.cap.release() # Mematikan webcam agar tidak nyala terus
        event.accept()