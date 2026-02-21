from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QLineEdit, QPushButton,
    QLabel, QMessageBox, QTextEdit
)
from PySide6.QtCore import Qt

class Dashboard(QWidget):
    def __init__(self, encryptor, storage):
        super().__init__()
        self.encryptor = encryptor
        self.storage = storage
        self.init_ui()

    def init_ui(self):
        # Professional Dark Theme
        self.setStyleSheet("background-color: #1e1e1e; color: #ffffff;")
        layout = QVBoxLayout(self)

        # --- SECTION 1: ADD NEW CREDENTIAL ---
        add_label = QLabel("➕ Add New Credential")
        add_label.setStyleSheet("color: #00ff00; font-weight: bold; font-size: 14px;")
        layout.addWidget(add_label)

        self.service_input = QLineEdit()
        self.service_input.setPlaceholderText("Service Name (e.g., GitHub, Gmail)")
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password) # Privacy first
        
        # Style inputs for dark mode
        input_style = "background-color: #2d2d2d; border: 1px solid #3d3d3d; padding: 5px; color: #00ff00;"
        self.service_input.setStyleSheet(input_style)
        self.pass_input.setStyleSheet(input_style)

        self.save_btn = QPushButton("Encrypt & Save to Database")
        self.save_btn.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold; padding: 8px;")
        
        layout.addWidget(self.service_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.save_btn)

        layout.addSpacing(20) # Visual separator

        # --- SECTION 2: MANAGEMENT LIST ---
        layout.addWidget(QLabel("📂 Stored Services:"))
        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet("""
            QListWidget { background-color: #2d2d2d; color: white; border: 1px solid #3d3d3d; }
            QListWidget::item:selected { background-color: #007acc; }
        """)
        layout.addWidget(self.list_widget)

        action_btns = QHBoxLayout()
        self.view_btn = QPushButton("👁 View Decrypted")
        self.delete_btn = QPushButton("🗑 Delete Entry")
        
        self.view_btn.setStyleSheet("background-color: #007acc; color: white; padding: 5px;")
        self.delete_btn.setStyleSheet("background-color: #c0392b; color: white; padding: 5px;")
        
        action_btns.addWidget(self.view_btn)
        action_btns.addWidget(self.delete_btn)
        layout.addLayout(action_btns)

        # --- SECTION 3: RAW DATABASE VIEWER ---
        layout.addWidget(QLabel("📟 Database Live View (Encrypted Hashes):"))
        self.db_viewer = QTextEdit()
        self.db_viewer.setReadOnly(True)
        self.db_viewer.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #00ff00;
                border: 1px solid #3d3d3d;
                font-family: 'Consolas', 'Courier New';
                font-size: 11px;
            }
        """)
        layout.addWidget(self.db_viewer)

        # --- SIGNALS ---
        self.save_btn.clicked.connect(self.save_entry)
        self.view_btn.clicked.connect(self.view_password)
        self.delete_btn.clicked.connect(self.delete_entry)
        
        self.load_entries()

    def save_entry(self):
        """Encrypts and commits a new password to the vault."""
        service = self.service_input.text().strip()
        pwd = self.pass_input.text().strip()

        if not service or not pwd:
            QMessageBox.warning(self, "Error", "All fields are required!")
            return

        # AES Encryption logic
        encrypted_pwd = self.encryptor.encrypt(pwd)
        
        # Persist to JSON database
        data = self.storage.load_vault()
        data[service] = encrypted_pwd
        self.storage.save_vault(data)

        # Refresh UI
        self.service_input.clear()
        self.pass_input.clear()
        self.load_entries()
        QMessageBox.information(self, "Success", f"Encrypted credentials for {service} saved!")

    def load_entries(self):
        """Updates the list and the raw database viewer."""
        self.list_widget.clear()
        data = self.storage.load_vault()
        
        db_content = "ID | SERVICE NAME | ENCRYPTED HASH\n" + "-"*40 + "\n"
        for i, (name, hsh) in enumerate(data.items()):
            self.list_widget.addItem(name)
            db_content += f"{i:02} | {name[:12]:<12} | {hsh}\n"
        
        self.db_viewer.setText(db_content if data else "DATABASE EMPTY")

    def view_password(self):
        """Decrypts selected entry."""
        item = self.list_widget.currentItem()
        if not item: return
        service = item.text()
        data = self.storage.load_vault()
        encrypted_val = data.get(service)
        if encrypted_val:
            decrypted = self.encryptor.decrypt(encrypted_val)
            QMessageBox.information(self, "Decrypted", f"Password for {service}: {decrypted}")

    def delete_entry(self):
        """Removes entry from database."""
        item = self.list_widget.currentItem()
        if not item: return
        service = item.text()
        data = self.storage.load_vault()
        if service in data:
            del data[service]
            self.storage.save_vault(data)
            self.load_entries()