from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, 
    QFrame, QGridLayout
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from models.absensi_model import AbsensiModel

class StatistikView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Statistik Absensi")
        self.resize(900, 700)
        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        # Layout Utama
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(25)

        # --- HEADER ---
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 10)
        
        title = QLabel("Dashboard Analitik")
        title.setObjectName("headerTitle")
        subtitle = QLabel("Ringkasan data kehadiran dan distribusi status absensi")
        subtitle.setObjectName("headerSubtitle")
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        self.main_layout.addWidget(header_container)

        # --- STATS CARDS ---
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(20)

        total = AbsensiModel.total_absensi()
        hari_ini = AbsensiModel.statistik_hari_ini()

        self.card_total = self.create_stat_card("TOTAL ABSENSI", str(total), "#3498db")
        self.card_today = self.create_stat_card("ABSENSI HARI INI", str(hari_ini), "#2ecc71")

        stats_layout.addWidget(self.card_total)
        stats_layout.addWidget(self.card_today)
        self.main_layout.addLayout(stats_layout)

        # --- CHART SECTION ---
        chart_frame = QFrame()
        chart_frame.setObjectName("chartContainer")
        chart_layout = QVBoxLayout(chart_frame)
        
        # Integrasi Matplotlib ke PyQt5
        self.canvas = self.create_pie_chart()
        if self.canvas:
            chart_layout.addWidget(self.canvas)
        else:
            no_data = QLabel("Data tidak tersedia untuk ditampilkan")
            no_data.setAlignment(Qt.AlignCenter)
            chart_layout.addWidget(no_data)

        self.main_layout.addWidget(chart_frame, 1) # Memberikan proporsi lebih besar ke chart

    def create_stat_card(self, title, value, color):
        card = QFrame()
        card.setObjectName("statCard")
        # Inline style khusus untuk border-left warna-warni
        card.setStyleSheet(f"#statCard {{ border-left: 5px solid {color}; }}")
        
        layout = QVBoxLayout(card)
        
        lbl_title = QLabel(title)
        lbl_title.setObjectName("cardTitle")
        
        lbl_value = QLabel(value)
        lbl_value.setObjectName("cardValue")
        
        layout.addWidget(lbl_title)
        layout.addWidget(lbl_value)
        
        return card

    def create_pie_chart(self):
        data = AbsensiModel.distribusi_status()
        if not data:
            return None

        # Possible statuses
        possible_statuses = ['Hadir', 'Izin', 'Sakit', 'Alpha']
        status_dict = {status: 0 for status in possible_statuses}

        # Update with actual data
        for row in data:
            status, count = row[0], row[1]
            if status in status_dict:
                status_dict[status] = count

        labels = list(status_dict.keys())
        values = list(status_dict.values())
        colors = ['#3498db', '#2ecc71', '#e74c3c', '#f1c40f', '#9b59b6']

        # Membuat Figure Matplotlib
        fig = Figure(figsize=(5, 4), dpi=100, facecolor='white')
        ax = fig.add_subplot(111)
        
        # Membuat Pie Chart
        wedges, texts, autotexts = ax.pie(
            values, labels=labels, autopct='%1.1f%%', 
            startangle=140, colors=colors,
            wedgeprops={'edgecolor': 'white', 'linewidth': 2}
        )
        
        # Styling teks di dalam chart
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_weight('bold')

        ax.set_title("Distribusi Status Kehadiran", pad=20, fontsize=14, fontweight='bold')
        ax.axis('equal')
        
        return FigureCanvas(fig)

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: 'Segoe UI', sans-serif;
            }
            #headerTitle {
                font-size: 26px;
                font-weight: bold;
                color: #2c3e50;
            }
            #headerSubtitle {
                font-size: 14px;
                color: #7f8c8d;
            }
            #statCard {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                padding: 15px;
            }
            #cardTitle {
                font-size: 12px;
                font-weight: bold;
                color: #95a5a6;
                text-transform: uppercase;
            }
            #cardValue {
                font-size: 32px;
                font-weight: bold;
                color: #2c3e50;
            }
            #chartContainer {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 15px;
                padding: 20px;
            }
        """)