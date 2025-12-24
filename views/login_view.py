from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QVBoxLayout, QHBoxLayout, QMessageBox, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QColor
from controllers.login_controller import LoginController
from controllers.dashboard_controller import DashboardController

class LoginView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = LoginController()
        self.setWindowTitle("Login - Absensi Mahasiswa")
        self.setFixedSize(400, 550)
        
        # Set window flags untuk frameless window dengan shadow
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        # Main container
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Card container
        self.card = QWidget()
        self.card.setObjectName("card")
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(20)
        
        # Add shadow effect to card
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 50))
        self.card.setGraphicsEffect(shadow)
        
        # Logo/Icon placeholder
        icon_label = QLabel("🎓")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFont(QFont("Segoe UI", 48))
        
        # Title
        title = QLabel("Absensi Mahasiswa")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Bold))
        
        # Subtitle
        subtitle = QLabel("Silakan login untuk melanjutkan")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setObjectName("subtitle")
        subtitle.setFont(QFont("Segoe UI", 10))
        
        # Username input with icon
        username_container = QWidget()
        username_layout = QHBoxLayout()
        username_layout.setContentsMargins(0, 0, 0, 0)
        username_layout.setSpacing(10)
        
        username_icon = QLabel("👤")
        username_icon.setFont(QFont("Segoe UI", 16))
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setObjectName("inputField")
        self.username_input.setMinimumHeight(45)
        self.username_input.setFont(QFont("Segoe UI", 11))
        
        username_layout.addWidget(username_icon)
        username_layout.addWidget(self.username_input)
        username_container.setLayout(username_layout)
        
        # Password input with icon
        password_container = QWidget()
        password_layout = QHBoxLayout()
        password_layout.setContentsMargins(0, 0, 0, 0)
        password_layout.setSpacing(10)
        
        password_icon = QLabel("🔒")
        password_icon.setFont(QFont("Segoe UI", 16))
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setObjectName("inputField")
        self.password_input.setMinimumHeight(45)
        self.password_input.setFont(QFont("Segoe UI", 11))
        self.password_input.returnPressed.connect(self.handle_login)
        
        password_layout.addWidget(password_icon)
        password_layout.addWidget(self.password_input)
        password_container.setLayout(password_layout)
        
        # Login button
        self.login_btn = QPushButton("LOGIN")
        self.login_btn.setObjectName("loginButton")
        self.login_btn.setMinimumHeight(50)
        self.login_btn.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.clicked.connect(self.handle_login)
        
        # Add widgets to card layout
        card_layout.addWidget(icon_label)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(20)
        card_layout.addWidget(username_container)
        card_layout.addWidget(password_container)
        card_layout.addSpacing(10)
        card_layout.addWidget(self.login_btn)
        card_layout.addStretch()
        
        self.card.setLayout(card_layout)
        main_layout.addWidget(self.card)
        self.setLayout(main_layout)

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background: transparent;
            }
            
            #card {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff, stop:1 #f8f9fa);
                border-radius: 20px;
            }
            
            #title {
                color: #2c3e50;
                margin-bottom: 5px;
            }
            
            #subtitle {
                color: #7f8c8d;
                margin-bottom: 10px;
            }
            
            #inputField {
                background-color: #f1f3f5;
                border: 2px solid #e9ecef;
                border-radius: 10px;
                padding: 10px 15px;
                color: #2c3e50;
            }
            
            #inputField:focus {
                border: 2px solid #4a90e2;
                background-color: #ffffff;
            }
            
            #loginButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                border: none;
                border-radius: 10px;
                padding: 12px;
                font-weight: bold;
            }
            
            #loginButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5568d3, stop:1 #63408b);
            }
            
            #loginButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4a5bbd, stop:1 #523575);
            }
        """)

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            self.show_error("Form Tidak Lengkap", "Username dan password harus diisi!")
            return

        user, error = self.controller.authenticate(username, password)

        if error:
            self.show_error("Login Gagal", error)
        else:
            self.dashboard = DashboardController.open_dashboard(user)
            self.close()
    
    def show_error(self, title, message):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #ffffff;
            }
            QMessageBox QLabel {
                color: #2c3e50;
                font-size: 11pt;
            }
            QPushButton {
                background-color: #4a90e2;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 20px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #357abd;
            }
        """)
        msg.exec_()
    
    # Support untuk drag window (karena frameless)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_position'):
            self.move(event.globalPos() - self.drag_position)
            event.accept()